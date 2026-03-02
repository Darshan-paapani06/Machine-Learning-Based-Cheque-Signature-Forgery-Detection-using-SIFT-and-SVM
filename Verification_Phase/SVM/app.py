"""
SigVerify Flask Server - majority vote across all user models
Run retrain.py first, then: python app.py
Open: http://localhost:5000
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os, pickle, cv2, numpy as np, tempfile
from scipy.cluster.vq import vq
import features, preproc

app = Flask(__name__, static_folder='.')
CORS(app)

user_models = None
if os.path.exists('models_per_user.pkl'):
    with open('models_per_user.pkl','rb') as f:
        user_models = pickle.load(f)
    print(f"[OK] Loaded {len(user_models)} per-user models")
else:
    print("[ERROR] Run retrain.py first!")

sift_obj = cv2.xfeatures2d.SIFT_create()

def get_12_features(img):
    aspect_ratio, bounding_rect_area, convex_hull_area, contours_area = \
        features.get_contour_features(img.copy(), display=False)
    ratio            = features.Ratio(img.copy())
    c0,c1            = features.Centroid(img.copy())
    ecc,sol          = features.EccentricitySolidity(img.copy())
    (sk0,sk1),(ku0,ku1) = features.SkewKurtosis(img.copy())
    return [aspect_ratio,
            convex_hull_area/bounding_rect_area,
            contours_area/bounding_rect_area,
            ratio, c0, c1, ecc, sol, sk0, sk1, ku0, ku1]

def predict_single(img_path):
    if user_models is None:
        return {'error': 'Run retrain.py first'}
    try:
        img = preproc.preproc(img_path, display=False)
        if img is None: return {'error': 'Could not preprocess image'}
        img_u8 = (img*255).astype(np.uint8) if img.max()<=1.0 else img.astype(np.uint8)

        kp, des = sift_obj.detectAndCompute(img_u8, None)
        if des is None or len(des)==0:
            return {'error': 'No keypoints detected — use a clearer signature image'}

        c = get_12_features(img_u8)

        # Run through ALL user models — majority vote
        votes_genuine = 0
        votes_forged  = 0
        scores = []

        for uid, m in user_models.items():
            try:
                k      = m['k']
                voc    = m['voc']
                scaler = m['scaler']
                clf    = m['clf']

                fv = np.zeros(k+12, 'float32')
                words, _ = vq(des.astype('float32'), voc)
                for w in words: fv[w] += 1
                for j in range(12): fv[k+j] = c[j]

                fv_sc = scaler.transform(fv.reshape(1,-1))
                pred  = int(clf.predict(fv_sc)[0])

                try:
                    score = float(clf.decision_function(fv_sc)[0])
                    scores.append(score)
                except: pass

                if pred == 2: votes_genuine += 1
                else:         votes_forged  += 1
            except: continue

        total_votes = votes_genuine + votes_forged
        if total_votes == 0:
            return {'error': 'Could not classify image'}

        is_genuine = votes_genuine > votes_forged
        gen_pct    = votes_genuine / total_votes * 100

        # Needle: 0=forged, 100=genuine
        avg_score = float(np.mean(scores)) if scores else (1.0 if is_genuine else -1.0)
        needle    = min(99, max(1, 50 + avg_score * 12))

        print(f"[PREDICT] Genuine:{votes_genuine} Forged:{votes_forged} → {'GENUINE' if is_genuine else 'FORGED'} (avg_score={avg_score:.3f})")

        return {
            'prediction':   'GENUINE' if is_genuine else 'FORGED',
            'is_genuine':   is_genuine,
            'needle':       round(needle, 1),
            'votes_genuine': votes_genuine,
            'votes_forged':  votes_forged,
            'keypoints':    len(kp) if kp else 0,
        }
    except Exception as e:
        return {'error': str(e)}

@app.route('/')
def index():
    return send_from_directory('.', 'sigverify_ui.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
    file = request.files['image']
    ext  = os.path.splitext(file.filename)[1] or '.jpg'
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        file.save(tmp.name); tmp_path = tmp.name
    try:    result = predict_single(tmp_path)
    finally:
        try: os.unlink(tmp_path)
        except: pass
    return jsonify(result)

if __name__ == '__main__':
    print("\n"+"="*50)
    print("  SigVerify Server")
    print("  http://localhost:5000")
    print("="*50+"\n")
    app.run(debug=False, port=5000)