# 🔬 PaperLens AI

A local multimodal research assistant built with Streamlit and Ollama.

## Features

- Multiple PDF uploads
- Research question answering
- Local AI-generated text answers
- PDF page previews
- AI-powered chart analysis
- Clickable source references
- Chat history

## Technologies

- Python
- Streamlit
- PyMuPDF
- Ollama
- Llama 3.2
- Gemma 3

## Installation

Install Python and Ollama first.

Install Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

Download local models:

```powershell
ollama pull llama3.2:1b
ollama pull gemma3:4b
```

Run the application:

```powershell
python -m streamlit run paperlens.py
```

## How It Works

1. Upload research PDFs.
2. Ask a question.
3. The app retrieves matching text.
4. Llama generates an answer using the retrieved text.
5. Select a PDF page to analyze charts with Gemma.

## Limitations

- Text retrieval uses keywords and synonyms.
- AI can make mistakes when interpreting charts.
- Scanned PDFs may require OCR.
- Local model speed depends on hardware.

## Author

Hemanth Mallela