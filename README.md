# Resume Optimizer

AI-powered tool to analyze your resume against job descriptions using local Ollama models.

## Features

- 📄 Upload PDF resumes
- 🎯 Compare against job descriptions
- 🧠 AI-powered analysis using Ollama (glm4/phi4-mini)
- 📊 Match score percentage
- ✅ Missing skills & keywords identification
- 💡 Improvement suggestions

## Prerequisites

1. **Python 3.10+** installed
2. **Ollama** installed and running
3. **glm4 model** pulled in Ollama

## Setup

### 1. Install Ollama and Pull Model

```bash
# Install Ollama from https://ollama.ai

# Pull the phi4-mini model (recommended - faster, lighter)
ollama pull phi4-mini

# Or use glm4 (higher quality but larger)
ollama pull glm4
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Ollama

Make sure Ollama is running:

```bash
ollama serve
```

### 4. Launch the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. **Upload Resume**: Click "Choose a PDF file" to upload your resume
2. **Enter Job Description**: Paste the job description in the text area
3. **Analyze**: Click "Analyze Resume" button
4. **View Results**: See match score, missing skills, and improvement suggestions

## Project Structure

```
Resume Optimizer/
├── app.py                 # Streamlit web interface
├── resume_analyzer.py     # Core analysis logic
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Troubleshooting

### Ollama not running
Make sure Ollama is installed and running:
```bash
ollama list
```

### Model not found
Pull the required model:
```bash
ollama pull glm4
```

### PDF extraction error
Ensure your PDF contains text (not scanned images). OCR may be needed for scanned PDFs.


