# NammaMind AI 🇮🇳

**One AI. Ten Languages. Every Subject. Every Student.**

NammaMind AI is a multilingual learning assistant prototype. Students can ask academic questions directly without uploading a PDF. They may optionally upload a text-based PDF and ask questions about its content.

## Current prototype features

- Chat-style question and answer interface.
- Subject selection for different academic areas.
- Language and explanation-style selection.
- Tamil + English academic terminology mode.
- Complete Tamil and full-English explanation modes.
- Optional PDF text extraction.
- Local LLM connection through Ollama.
- Basic quiz generation from the current learning conversation.

## Important development status

This repository is an early prototype, not the completed hackathon product. The following features are planned and require further implementation and testing:

- Reliable support for all 10 planned languages.
- Voice input and spoken answers.
- Retrieval-Augmented Generation (RAG) with a vector database.
- More accurate page-level citations.
- Interactive quiz answering and automatic grading.
- Weak-topic detection and adaptive re-teaching.
- Learning progress tracking.
- Evaluation datasets, tests and safety checks.

Do not describe planned features as completed until they work and have been tested.

## Requirements

- Python 3.10 or later.
- Ollama installed and running locally.
- An Ollama model downloaded on your computer.

This starter uses a local model, so it does not require a paid model API key. Model performance and supported languages depend on the model you install.

## Setup

### 1. Download or clone this repository

```bash
git clone https://github.com/YOUR-USERNAME/NammaMind-AI.git
cd NammaMind-AI
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Install Ollama from:

https://ollama.com/

Then download the default model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running. The app expects the Ollama service at:

```text
http://localhost:11434
```

### 5. Run the application

```bash
streamlit run app.py
```

Streamlit will display a local address, usually:

```text
http://localhost:8501
```

Open that address in your browser.

## Configuration

The default model is `qwen2.5:3b`. You can change it with environment variables.

Windows PowerShell:

```powershell
$env:OLLAMA_MODEL="your-installed-model"
$env:OLLAMA_URL="http://localhost:11434"
streamlit run app.py
```

macOS / Linux:

```bash
export OLLAMA_MODEL="your-installed-model"
export OLLAMA_URL="http://localhost:11434"
streamlit run app.py
```

Use a model that is already installed in Ollama.

## PDF notes

- PDF upload is optional.
- The prototype extracts selectable text from PDFs.
- Scanned PDFs containing only images are not supported by this starter version.
- Only a limited excerpt of the extracted text is included in the model prompt.
- The current implementation is not yet a full RAG pipeline and should not be treated as a reliable document search system.

## Responsible use

AI-generated answers can contain mistakes. Students should verify important academic information with trusted learning materials and teachers. Do not upload private, confidential or personally identifying information.

## Technology

- Python
- Streamlit
- Ollama
- Requests
- pypdf

## License

Choose and add a license before publishing if you want to specify how others may reuse the project. Do not claim a license that you have not added.

## Theme and visibility

The app ships with a light theme in `.streamlit/config.toml`, so text, the
"Ask NammaMind anything" chat box, dropdowns and the upload area all use dark
text on light backgrounds. The custom CSS in `app.py` also sets explicit text
colours on these elements, so they stay readable if you switch Streamlit to
dark mode from the menu (⋮ → Settings → Theme).

If you change the colours, keep text and background contrast high.
