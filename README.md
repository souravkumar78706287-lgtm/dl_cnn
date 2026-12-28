# 🩻 Pneumonia Detection Using Deep Learning

An AI-powered chest X-ray classification application built using **Convolutional Neural Networks (CNN)** and **Streamlit**. The application analyses chest X-ray images and predicts whether they show signs associated with pneumonia.

## 🚀 Project Overview

Pneumonia is a respiratory infection that affects the lungs. Early identification and appropriate medical evaluation are important.

This project uses Deep Learning and Computer Vision to classify chest X-ray images into two categories:

- **NORMAL** – Chest X-ray classified as normal.
- **PNEUMONIA** – Chest X-ray classified as showing signs associated with pneumonia.

Users can upload an X-ray image through an interactive Streamlit web application and receive the model's prediction score.

## ✨ Features

- CNN-based chest X-ray classification.
- Binary classification: NORMAL and PNEUMONIA.
- Image upload support for JPG, JPEG and PNG.
- Automatic image preprocessing and resizing.
- Model-generated pneumonia score.
- Interactive Streamlit user interface.
- Real-time inference on uploaded images.

## 🧠 Deep Learning Architecture

The project uses a Convolutional Neural Network (CNN).

The architecture includes:

- Convolutional layers for extracting image features.
- Batch Normalization for stabilising training.
- Max Pooling for spatial dimension reduction.
- Dropout for reducing overfitting.
- Fully Connected layers for classification.
- Sigmoid activation for binary prediction.

### Model Configuration

| Parameter | Value |
|---|---|
| Model | CNN |
| Input image size | 150 × 150 |
| Input channels | 1 (Grayscale) |
| Number of classes | 2 |
| Output activation | Sigmoid |
| Loss function | Binary Crossentropy |
| Optimizer | Adam |
| Batch size | 32 |
| Maximum epochs | 20 |
| Regularization | Dropout |
| Normalization | Batch Normalization |

## 📊 Dataset

The project uses the Chest X-Ray Images (Pneumonia) dataset.

**Dataset source:** Paul Mooney – Chest X-Ray Images (Pneumonia)

Dataset classes:

```text
chest_xray/
│
├── train/
│   ├── NORMAL/
│   └── PNEUMONIA/
│
├── test/
│   ├── NORMAL/
│   └── PNEUMONIA/
│
└── val/
    ├── NORMAL/
    └── PNEUMONIA/
```

### Dataset Distribution

| Dataset | NORMAL | PNEUMONIA |
|---|---:|---:|
| Training | 1,073 | 3,099 |
| Validation | 268 | 776 |
| Testing | 234 | 390 |
| Total | 1,575 | 4,265 |

The original training dataset was split into training and validation subsets using an 80:20 split with stratification.

Class weights were also used during training to address class imbalance.

## 📈 Model Performance

The following results were obtained during evaluation on the test dataset:

| Metric | Result |
|---|---:|
| Test Accuracy | 85.58% |
| Normal Precision | 92% |
| Normal Recall | 67% |
| Normal F1-score | 78% |
| Pneumonia Precision | 83% |
| Pneumonia Recall | 97% |
| Pneumonia F1-score | 89% |

### Confusion Matrix

```text
                 Predicted
                 Normal  Pneumonia

Actual Normal      157       77
Actual Pneumonia    13      377
```

The model achieved approximately 85.58% test accuracy, with a pneumonia recall of approximately 97%.

These results are from the reported experimental evaluation and have not established clinical effectiveness. Further validation on independent datasets is necessary.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| TensorFlow / Keras | Deep Learning |
| CNN | Image classification |
| OpenCV | Image preprocessing |
| NumPy | Numerical operations |
| Streamlit | Web application |
| Scikit-learn | Model evaluation |
| Matplotlib | Visualization |

## 📂 Project Structure

```text
Pneumonia-Detection/
│
├── app.py
├── pneumonia_model.keras
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Pneumonia-Detection
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 🖥️ Application Workflow

1. Open the Streamlit application.
2. Upload a chest X-ray image.
3. The image is converted to grayscale.
4. The image is resized to 150 × 150 pixels.
5. Pixel values are normalized.
6. The trained CNN processes the image.
7. The application displays the predicted class and pneumonia score.

## 🔮 Future Improvements

- Improve model generalization using data augmentation.
- Experiment with transfer learning architectures such as ResNet50 and DenseNet121.
- Improve sensitivity and specificity through further evaluation.
- Add Grad-CAM visualizations to highlight image regions influencing predictions.
- Evaluate probability calibration.
- Deploy the application online.
- Validate performance using independent clinical datasets.

## ⚠️ Medical Disclaimer

This project is developed for educational and research purposes only.

The model's output is an experimental prediction score, not a clinically validated probability or medical diagnosis. It must not be used to diagnose, rule out, or make treatment decisions about pneumonia.

Always consult a qualified healthcare professional for medical evaluation.

## 👨‍💻 Author

**Sourav**

B.Tech – Computer Science and Engineering (AI & ML)

BIT Mesra

---

⭐ If you find this project interesting, consider giving the repository a star!
