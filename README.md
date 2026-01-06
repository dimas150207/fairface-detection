# FairFace Detection Web App

A modern Flask-based web application that uses a trained FairFace multi-task Keras model to predict **Age**, **Gender**, and **Race** from images or real-time webcam feed.

## 📁 Project Structure

```text
├── app/
│   ├── app.py              # Main Flask entry point
│   ├── controller/         # Logic & Predictor class
│   ├── static/             # CSS and JS assets
│   └── templates/          # HTML templates (JinJa2)
├── models/                 # Pre-trained Keras models (.h5)
├── tests/                  # Verification and test scripts
├── dataset/                # Data storage (ignored by git)
├── notebooks/              # Training and research notebooks
├── requirements.txt        # Python dependencies
├── wsgi.py                 # Production-ready entry point (Waitress)
└── Dockerfile              # Container configuration
```

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- Virtual Environment (Recommended)

### 2. Installation
```powershell
# Clone the repository
git clone <your-repo-url>
cd fairface-utama

# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate     # Linux/macOS

# Install dependencies
pip install -r requirements.txt
```

### 3. Running Locally
```powershell
# Run the development server
python app/app.py
```
The app will be available at `http://localhost:5000`.

## 🛠 Features
- **Upload Mode**: Analyze any image file (JPG/PNG).
- **Real-time Mode**: Live detection using your webcam with face tracking and overlays.
- **Glassmorphism UI**: A premium, modern design for a better user experience.

## 🐳 Docker Support
```bash
docker build -t fairface-detection .
docker run -p 5000:5000 fairface-detection
```

## 📜 CI/CD
This repository includes workflows for:
- **Google Cloud Run**
- **Render**
- **Docker Hub / GHCR**

---
Developed as part of the FairFace Detection Project.
