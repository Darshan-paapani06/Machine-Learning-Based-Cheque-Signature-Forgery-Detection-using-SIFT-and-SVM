"""
retrain.py - Train 29 per-user models + majority vote
Run ONCE: python retrain.py
"""
import os, pickle, cv2, numpy as np
from scipy.cluster.vq import kmeans, vq
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC
import features, preproc

print("="*50)
print("  SigVerify - Per-User Model Training")
print("="*50)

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

def extract(path):
    img = preproc.preproc(path, display=False)
    if img is None: return None, None
    img_u8 = (img*255).astype(np.uint8) if img.max()<=1.0 else img.astype(np.uint8)
    kp, des = sift_obj.detectAndCompute(img_u8, None)
    if des is None or len(des)==0: return None, None
    c = get_12_features(img_u8)
    return des, c

# Group files by user ID (first 3 chars of filename)
genuine_dir = 'data/genuine'
forged_dir  = 'data/forged'

genuine_by_user = {}
for f in sorted(os.listdir(genuine_dir)):
    uid = f[:3]
    genuine_by_user.setdefault(uid, []).append(os.path.join(genuine_dir, f))

forged_by_user = {}
for f in sorted(os.listdir(forged_dir)):
    uid = f[2:5]  # forged file: 021001 → user is chars 2-4 = "1001"... 
    # Actually forged naming: 021001 = forger02, victim01
    # victim user id = chars 2:5
    uid = f[2:5].lstrip('0') or '0'
    uid = f[2:5]  # keep as string key matching genuine
    forged_by_user.setdefault(uid, []).append(os.path.join(forged_dir, f))

# Re-do: genuine key = first 3 chars e.g. "001"
# forged key: 021001 → victim = "001", forger = "02"
forged_by_user = {}
for f in sorted(os.listdir(forged_dir)):
    victim_id = f[2:5]   # e.g. "021001" → "1001"... no
    # Format: 021001_000.png
    # First digit = ?, next 2 = forger, next 3 = victim
    # Actually from svm_run.py analysis: user IDs 1-29
    # genuine: 001001, 002002 ... user ID = first 3
    # forged:  021001 = forger 02 targeting user 1 → victim = last 3 of first 6
    victim_id = f[3:6]   # "001" for 021001
    forged_by_user.setdefault(victim_id, []).append(os.path.join(forged_dir, f))

print(f"[INFO] Found {len(genuine_by_user)} genuine users, {len(forged_by_user)} forged user groups")

# Train one model per user
user_models = {}
total_cor = 0; total_all = 0

for uid in sorted(genuine_by_user.keys()):
    gen_paths  = genuine_by_user.get(uid, [])
    forg_paths = forged_by_user.get(uid, [])
    if len(gen_paths) < 3 or len(forg_paths) < 3:
        continue

    des_list = []; c_list = []; labels = []

    for path in gen_paths:
        des, c = extract(path)
        if des is not None:
            des_list.append(des); c_list.append(c); labels.append(2)

    for path in forg_paths:
        des, c = extract(path)
        if des is not None:
            des_list.append(des); c_list.append(c); labels.append(1)

    if len(des_list) < 4: continue

    all_des = np.vstack(des_list)
    k = min(50, len(all_des)-1)
    try:
        voc, _ = kmeans(all_des.astype('float32'), k, 1)
    except: continue

    im_features = np.zeros((len(des_list), k+12), 'float32')
    for i, des in enumerate(des_list):
        words, _ = vq(des.astype('float32'), voc)
        for w in words: im_features[i][w] += 1
        for j in range(12): im_features[i][k+j] = c_list[i][j]

    scaler = StandardScaler().fit(im_features)
    im_sc  = scaler.transform(im_features)

    # Train on first 3 gen + 3 forg, test on rest (same as svm_run.py)
    n_gen  = labels.count(2)
    n_forg = labels.count(1)
    gen_idx  = [i for i,l in enumerate(labels) if l==2]
    forg_idx = [i for i,l in enumerate(labels) if l==1]

    train_idx = gen_idx[:3] + forg_idx[:3]
    test_idx  = gen_idx[3:] + forg_idx[3:]

    X_train = im_sc[train_idx]; y_train = [labels[i] for i in train_idx]
    X_test  = im_sc[test_idx];  y_test  = [labels[i] for i in test_idx]

    clf = LinearSVC(max_iter=5000)
    try:
        clf.fit(X_train, y_train)
    except: continue

    if len(X_test) > 0:
        preds = clf.predict(X_test)
        cor   = sum(p==t for p,t in zip(preds, y_test))
        total_cor += cor; total_all += len(y_test)

    user_models[uid] = {'clf': clf, 'voc': voc, 'scaler': scaler, 'k': k}
    print(f"  [OK] User {uid} — {len(gen_paths)} genuine, {len(forg_paths)} forged")

acc = total_cor/total_all*100 if total_all>0 else 0
print(f"\n[OK] Trained {len(user_models)} user models")
print(f"[OK] Overall accuracy: {acc:.2f}%")

pickle.dump(user_models, open('models_per_user.pkl','wb'))
print("[OK] Saved: models_per_user.pkl")
print("="*50)
print("  Now run: python app.py")
print("="*50)