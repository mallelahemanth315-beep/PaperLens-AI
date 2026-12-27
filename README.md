# 🔬 PaperLens AI

A local multimodal AI research assistant that lets users explore research PDFs, ask questions, and analyze charts.

## 📸 Dashboard Preview

![PaperLens AI Dashboard](dashboard.png)

## ✨ Features

- 📄 Multiple PDF uploads
- 💬 AI-powered research chat
- 🔍 Keyword and synonym search
- 📊 AI chart analysis
- 🖼️ PDF page previews
- 📌 Clickable source references
- 🧠 Local AI using Ollama
- 🎨 Interactive Streamlit dashboard

## 🛠️ Technologies

- Python
- Streamlit
- PyMuPDF
- Ollama
- Llama 3.2
- Gemma 3

## 📂 Project Structure

```text
PaperLens-AI/
├── paperlens.py
├── evaluate.py
├── requirements.txt
├── dashboard.png
├── README.md
└── .gitignore
```

## 🚀 Installation

### 1. Clone the repository

```powershell
git clone https://github.com/mallelahemanth315-beep/PaperLens-AI.git
cd PaperLens-AI
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

https://ollama.com/download/windows

### 5. Download AI models

```powershell
ollama pull llama3.2:1b
ollama pull gemma3:4b
```

### 6. Run PaperLens AI

```powershell
.\.venv\Scripts\python.exe -m streamlit run paperlens.py
```

## 🧠 How It Works

1. Upload research PDFs.
2. Extract text from each page.
3. Search for relevant passages.
4. Generate answers using Llama 3.2.
5. Display source pages.
6. Analyze charts using Gemma 3.

## 📊 Evaluation

The `evaluate.py` script tests retrieval accuracy using sample PDFs.

Place `machine-learning.pdf` and `renewable-energy.pdf` in the project folder before running the evaluation.

```powershell
.\.venv\Scripts\python.exe evaluate.py
```

## ⚠️ Limitations

- Search currently uses keywords and synonyms.
- Chart analysis may misread small labels or values.
- Scanned PDFs may require OCR.
- AI response speed depends on hardware.

## 👨‍💻 Author

Hemanth Mallela