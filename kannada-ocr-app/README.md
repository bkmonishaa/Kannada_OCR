# Kannada OCR & AI Enhancement Pipeline

An advanced, full-stack Optical Character Recognition (OCR) application specifically engineered for the Kannada language. This system seamlessly extracts text from complex PDF layouts, aggressively pre-processes the images for maximum clarity, and leverages Google's Gemini AI to correct OCR errors, fix broken conjuncts, and improve grammar.

---

## 🎯 Core Capabilities

### 1. Advanced Image Pre-Processing & OCR
- **High-Resolution PDF Conversion**: Extracts PDF pages to high-quality images via PyMuPDF (3.5x scale) to preserve text fidelity.
- **Aggressive Image Enhancement**: Applies Gamma Correction (0.5), Contrast Stretching, CLAHE, Unsharp Masking, and Bilateral Filtering.
- **Smart Binarization**: Evaluates 5 different thresholding techniques (Otsu, Adaptive-Gaussian, Adaptive-Mean, Triangle, Custom) and automatically selects the one yielding the best text density.
- **Robust Column Detection**: Analyzes vertical projections with heavy smoothing and valley detection to intelligently parse multi-column layouts.
- **Tesseract Engine**: Uses customized Tesseract configurations (`--oem 3 --psm 6 -l kan`) with confidence scoring.

### 2. AI-Powered Refinement (Gemini Pro)
- **Contextual Correction**: Raw text is passed to Gemini Pro to fix common Kannada OCR pitfalls.
- **Grammar & Conjuncts**: Specifically prompted to fix broken conjuncts, correct word boundaries, spacing, and sentence structures.

### 3. Modern React User Interface
- **Bilingual Interface**: Full toggle support between English and Kannada UI text.
- **Dynamic Theming**: Custom Glassmorphism design with Light and Dark mode variations.
- **Live Progress Tracking**: Real-time visual feedback across 4 processing stages (Upload → OCR Processing → AI Enhancement → Complete).
- **Export Options**: 1-click "Copy to Clipboard" and "Download as .txt".

### 4. Automated Reporting
- **Word Document Generation**: Automatically compiles the processed text, AI confidence scores, and statistics into a formatted `.docx` file (using "Noto Sans Kannada" font).
- **Visual Debugging**: Generates bounding-box annotated images of the detected columns and text regions in a `debug_annotations/` folder.

---

## 🛠️ Technology Stack

**Frontend (Client)**
- **React.js** (Create React App)
- Pure CSS with dynamic inline theme handling (No external UI libraries)

**Backend (API Server)**
- **Python 3**
- **Flask** & **Flask-CORS** (REST API)
- **OpenCV (`cv2`)** & **Pillow (`PIL`)** (Computer Vision & Image Manipulation)
- **PyMuPDF (`fitz`)** (PDF Rendering)
- **PyTesseract** (OCR Engine)
- **Requests** (Gemini API Integration)
- **python-docx** (Report Generation)

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
1. **Node.js** (v14+)
2. **Python** (v3.8+)
3. **Tesseract OCR**: Must be installed on your system with the Kannada language data pack (`kan`).
   - *Windows*: Download installer and add to system PATH.
   - *Linux*: `sudo apt install tesseract-ocr tesseract-ocr-kan`
   - *macOS*: `brew install tesseract tesseract-lang`

---

## 🚀 Setup and Installation

### Step 1: Backend Setup (Python API)

1. Navigate to the **project root directory** (where `backend.py` is located).
2. Install the required Python packages:
   ```bash
   pip install flask flask-cors opencv-python pytesseract PyMuPDF Pillow requests python-docx
   ```
3. Setup your Gemini AI API key. Open (or create) the `api.py` file in the root directory and add your key:
   ```python
   # api.py
   GEMINI_API_KEY = "your_google_gemini_api_key_here"
   ```
4. Start the Flask backend server:
   ```bash
   python backend.py
   ```
   *The API will start running on `http://localhost:5000`.*

### Step 2: Frontend Setup (React App)

1. Open a new terminal and navigate to the React app directory:
   ```bash
   cd kannada-ocr-app
   ```
2. Install the Node modules:
   ```bash
   npm install
   ```
3. Start the React development server:
   ```bash
   npm start
   ```
   *The UI will launch in your browser at `http://localhost:3000`.*

---

## 💡 Usage Guide

1. Open the application at `http://localhost:3000`.
2. Use the toggle buttons at the top right to select your preferred **Theme** (Light/Dark) and **Language** (English/Kannada).
3. Drag and drop a Kannada PDF into the upload zone (or click to browse).
4. Click **Start AI Processing**. Wait as the pipeline extracts the text, runs image enhancement, and queries the Gemini AI.
5. Once complete, the refined text will appear in the text area.
6. Use the **Download** or **Copy** buttons to retrieve your text. 
7. Check the project root directory for the automatically generated `.docx` report and the `debug_annotations/` folder for visual proof of the column detection.
