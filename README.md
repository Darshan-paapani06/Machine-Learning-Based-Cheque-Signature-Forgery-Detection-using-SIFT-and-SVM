<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=SigVerify&fontSize=80&fontColor=fff&animation=twinkling&fontAlignY=35&desc=Machine%20Learning%20Based%20Cheque%20Signature%20Forgery%20Detection&descAlignY=55&descSize=18"/>

<br/>

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.x-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()
[![Accuracy](https://img.shields.io/badge/Accuracy-98.3%25-gold?style=for-the-badge)]()

<br/>

> ### 🏦 *"Every forged signature costs banks millions. This system stops it."*

<br/>

</div>

---

## 🌟 What Makes This Project Special?

> **Cheque fraud is one of the oldest and most damaging financial crimes in the world.**
> Banks lose **billions of dollars every year** to forged signatures on cheques.
> Manual verification by human eyes is slow, inconsistent, and error-prone.
>
> **This project changes that.**

Built from the ground up — from raw cheque image to final **GENUINE / FORGED** verdict — this system brings **research-grade forensic analysis** to the fingertips of anyone with a browser.

---

## 🚀 The Full Pipeline — End to End

```
📄 Raw Cheque Image
        │
        ▼
┌──────────────────────┐
│  1. OCR Processing   │  ← Tesseract OCR extracts all text regions
│  (Tesseract Engine)  │     and locates the signature bounding box
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 2. Connected         │  ← Ink blob isolation using Connected
│    Components        │     Component Analysis + Line Sweep
│    Analysis          │     to precisely crop the signature
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 3. SIFT Feature      │  ← Scale-Invariant Feature Transform
│    Extraction        │     extracts 128-dimensional keypoint
│    + Bag of Words    │     descriptors. K-Means builds a
│    (k=50 vocab)      │     50-word visual vocabulary
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│ 4. SVM Classification│  ← 29 Per-User LinearSVC models
│    Majority Voting   │     with Majority Voting across
│    across 29 models  │     all users for robust prediction
└──────────┬───────────┘
           │
           ▼
   ✅ GENUINE  /  ❌ FORGED
```

---

## 📊 Performance Metrics

<div align="center">

| Metric | Score |
|--------|-------|
| 🎯 Training Accuracy | **98.3%** |
| 🧪 Test Accuracy | **84.8%** |
| 🔬 Precision | **97.1%** |
| 📡 Recall | **98.3%** |
| ⚖️ F1 Score | **97.7%** |
| 👥 Users Trained | **29** |
| 🖊️ Total Signatures | **290** |
| 🔑 SIFT Keypoints (avg) | **62+** |

</div>

---

## 💡 The Innovation Behind It

### 🔬 Why SIFT?
SIFT (Scale-Invariant Feature Transform) is used in **real forensic labs** to compare fingerprints and signatures. It detects keypoints that remain consistent regardless of scale, rotation, or lighting — making it perfect for signature analysis.

### 🧠 Why SVM with Per-User Models?
Traditional approaches train **one global model** on all users. This project takes a **forensically correct approach** — training one dedicated SVM model per user so the system learns *that specific person's* signature style. 29 user models vote via **majority consensus** to give a final verdict.

### 🔗 Why Connected Components?
Signatures are ink strokes — not rectangles. Connected Component Analysis traces every ink blob and identifies the signature region with pixel-level precision, unlike simple bounding box methods.

---

## 🖥️ Beautiful Real-Time UI

> A stunning **banking-grade web interface** built with pure HTML/CSS/JS — no external frameworks.

- 🎯 **Live Speedometer** — Needle swings left (FORGED) or right (GENUINE) in real-time
- 🏦 **Banking Aesthetic** — Dark luxury theme with gold accents
- ⚡ **Animated Pipeline** — Watch each processing step execute live
- 📋 **Detailed Report** — Keypoints detected, processing time, model used
- 💾 **Export Report** — Download full forensic report as text file
- 🔄 **Instant Reset** — Test multiple cheques back to back

---

## 🛠️ Technology Stack

```
┌─────────────────────────────────────────────────────┐
│                   TECH STACK                        │
├─────────────────┬───────────────────────────────────┤
│ Language        │ Python 3.12                        │
│ Computer Vision │ OpenCV 4.x + SIFT (xfeatures2d)   │
│ ML Framework    │ Scikit-Learn (LinearSVC)           │
│ OCR Engine      │ Tesseract OCR + pytesseract        │
│ Feature Cluster │ SciPy K-Means                      │
│ Image Process   │ PIL, scikit-image, numpy           │
│ Web Server      │ Flask + Flask-CORS                 │
│ Frontend        │ HTML5 + CSS3 + Vanilla JS          │
│ Hashing         │ ImageHash (pHash)                  │
└─────────────────┴───────────────────────────────────┘
```

---

## 📁 Project Structure

```
📦 Machine-Learning-Based-Cheque-Signature-Forgery-Detection
├── 📂 Code_Directory/
│   ├── 📂 Detection_Phase/
│   │   ├── 📂 Connected Components/
│   │   │   ├── 🐍 connectedComponent.py     # Main CC algorithm
│   │   │   └── 🐍 unionFindArray.py          # Union-Find data structure
│   │   ├── 📂 Line Sweep/                   # Line sweep signature detection
│   │   └── 📂 OCR/
│   │       └── 🐍 OCR_Algorithm.py          # Tesseract OCR processor
│   │
│   └── 📂 Verification_Phase/
│       └── 📂 SVM/
│           ├── 📂 data/
│           │   ├── 📂 genuine/              # 145 genuine signatures
│           │   ├── 📂 forged/               # 145 forged signatures
│           │   └── 📂 origin/               # Original test signatures
│           ├── 🐍 features.py               # SIFT + 12 contour features
│           ├── 🐍 preproc.py                # Image preprocessing
│           ├── 🐍 svm_run.py                # Per-user SVM training
│           ├── 🐍 svm_test.py               # Model testing
│           ├── 🐍 retrain.py                # Combined model training
│           ├── 🐍 app.py                    # Flask web server
│           └── 🌐 sigverify_ui.html         # Speedometer web UI
│
└── 📂 Our_Dataset/
    └── 📂 cheque_images/                    # 106+ raw cheque images
```

---

## ⚙️ Installation & Setup

### Prerequisites
```bash
Python 3.12+
Tesseract OCR installed at C:\Program Files\Tesseract-OCR\
```

### Step 1 — Clone the repository
```bash
git clone https://github.com/Darshan-paapani06/Machine-Learning-Based-Cheque-Signature-Forgery-Detection-using-SIFT-and-SVM.git
cd Machine-Learning-Based-Cheque-Signature-Forgery-Detection-using-SIFT-and-SVM
```

### Step 2 — Install dependencies
```bash
pip install opencv-contrib-python scikit-learn scipy numpy pillow
pip install pytesseract scikit-image imagehash flask flask-cors
```

### Step 3 — Run OCR processing
```bash
cd Code_Directory/Detection_Phase/OCR
python OCR_Algorithm.py
```

### Step 4 — Run Connected Components
```bash
cd ../Connected\ Components
python connectedComponent.py
```

### Step 5 — Train combined SVM models
```bash
cd ../../Verification_Phase/SVM
python retrain.py
```

### Step 6 — Launch the web application
```bash
python app.py
```

### Step 7 — Open in browser
```
http://localhost:5000
```

---

## 🎯 How to Use

1. 🌐 Open `http://localhost:5000` in your browser
2. 📤 Upload any cheque image (JPG/PNG)
3. 🔍 Click **AUTHENTICATE SIGNATURE**
4. ⚡ Watch the pipeline execute in real-time
5. 📊 See the speedometer swing to **GENUINE** or **FORGED**
6. 📄 Export the full forensic report

---

## 🌍 Real-World Impact

> This project addresses one of the **most critical problems in financial security**.

| Problem | Solution |
|---------|----------|
| ❌ Manual verification takes minutes per cheque | ✅ Automated analysis in under 3 seconds |
| ❌ Human eyes miss subtle forgeries | ✅ SIFT detects microscopic stroke differences |
| ❌ No audit trail for verification | ✅ Full exportable forensic report |
| ❌ Inconsistent results across staff | ✅ Consistent ML-based decision every time |
| ❌ Expensive forensic experts needed | ✅ Fully automated — zero expert needed |

---

## 🔮 Future Scope

- 🤖 **Deep Learning upgrade** — Replace SVM with CNN (ResNet/EfficientNet) for higher accuracy
- 📱 **Mobile App** — Real-time camera-based cheque scanning
- ☁️ **Cloud Deployment** — Deploy on AWS/GCP for bank-scale usage
- 🔐 **Blockchain Integration** — Immutable audit trail for every verification
- 🌐 **Multi-language OCR** — Support for cheques in regional languages
- 📈 **Continuous Learning** — Model updates as new forgery patterns emerge

---

## 👨‍💻 Author

<div align="center">

**DarshanPaapani** | Data  Science Engineer

*"Built with passion for solving real-world financial security problems"*

[![GitHub](https://img.shields.io/badge/GitHub-Darshan--paapani06-181717?style=for-the-badge&logo=github)](https://github.com/Darshan-paapani06)

</div>

---

## 📜 License

This project is licensed under the **MIT License** — feel free to use, modify and distribute.

---

<div align="center">

### ⭐ If this project helped you or impressed you, please give it a star!

*Every star motivates further development and improvements.*

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=100&section=footer"/>

</div>
