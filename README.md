# AI Document Intelligence

An enterprise-grade document analysis and structured information extraction dashboard. Designed for analysts, researchers, consultants, and knowledge workers to rapidly parse, understand, and organize information from long documents.

Built with **Python**, **Streamlit**, and the official **Google Gen AI SDK** utilizing Gemini's native Structured Outputs.

---

## 📋 Table of Contents
- [Problem Solved](#-problem-solved)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Setup & Installation](#-setup--installation)
- [How to Run](#-how-to-run)
- [Environment Variables](#-environment-variables)
- [AI Disclaimers & Safety](#-ai-disclaimers--safety)
- [Limitations & Future Enhancements](#-limitations--future-enhancements)

---

## 💡 Problem Solved

Knowledge workers waste hours reading through long, unstructured corporate documents (quarterly earnings reports, project charters, environmental policies, vendor contracts) just to pull out key milestones, action items, stakeholders, and risks. 

**AI Document Intelligence** automates this extraction workflow. It parses text, Word, and PDF documents, and calls Gemini with a strict schema to deliver a standardized, zero-hallucination structured memo ready for download in Markdown or JSON format.

---

## ✨ Key Features

- 📤 **Multi-Format Parsing:** Support for `.txt`, `.docx` (Word), and `.pdf` files.
- 📝 **Plain Text Ingestion:** Quick copy-paste container for web articles, notes, or memos.
- 🤖 **Structured AI Intelligence:** Leverages `google-genai` and `pydantic` to enforce strict response formats. No broken JSON or missing fields.
- 🏛️ **Linear-Inspired Dashboard UI:** Interactive tabs and structured panels mapping to the data hierarchy (Overview, Strategic Insights, Timeline/Dates, Next Steps, Reliability).
- 📂 **Export Actions:** Download the generated intelligence report as formatted Markdown (`.md`) or data-interchange JSON (`.json`) with audit metadata.
- ⚡ **Demo Autoloading:** Ready-made sample files (Financial Report, Project Charter, Sustainability Policy) to instantly test the tool's performance.

---

## 🏗️ Architecture

```
                       ┌─────────────────────────┐
                       │   User Interface (UI)   │
                       │     (Streamlit App)     │
                       └────────────┬────────────┘
                                    │ Upload File / Paste Text
                                    ▼
                       ┌─────────────────────────┐
                       │   Document Parsers      │
                       │ (PDF, Word, Text bytes) │
                       └────────────┬────────────┘
                                    │ Extracted Raw Text
                                    ▼
                       ┌─────────────────────────┐
                       │  Gemini AI Analyzer     │
                       │  (Pydantic Schema check)│
                       └────────────┬────────────┘
                                    │ JSON Response
                                    ▼
                       ┌─────────────────────────┐
                       │   Structured Report     │
                       │   (Markdown / JSON)     │
                       └─────────────────────────┘
```

---

## 🛠️ Tech Stack

- **Core:** Python 3.10+
- **Frontend / Interface:** Streamlit (v1.35+)
- **GenAI Engine:** Google Gen AI SDK (`google-genai`)
- **Document Extractors:** PyPDF2 (PDF), python-docx (DOCX)
- **Data Validation:** Pydantic v2

---

## ⚙️ Setup & Installation

### 1. Prerequisites
Ensure you have **Python 3.10** or higher installed. Check your version with:
```bash
python3 --version
```

### 2. Clone the Repository
```bash
git clone https://github.com/your-username/ai-document-intelligence.git
cd ai-document-intelligence
```

### 3. Create a Virtual Environment (Optional but Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🔒 Environment Variables

1. Copy the environment template:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and configure your Google Gemini API key:
   ```env
   GEMINI_API_KEY=AIzaSy...your_actual_key_here
   ```
   *Note: You can obtain an API key for free from [Google AI Studio](https://aistudio.google.com/).*

---

## 🚀 How to Run

1. Initialize the sample documents folder:
   ```bash
   python3 sample_documents/sample_generator.py
   ```
2. Start the Streamlit application:
   ```bash
   streamlit run app.py
   ```
3. Open your browser and navigate to the local address displayed in the terminal (typically `http://localhost:8501`).

---

## 🛡️ AI Disclaimers & Safety

> [!IMPORTANT]
> **This tool assists users by accelerating information organization and summarization. Human judgment remains essential when making decisions based on AI-generated insights.** 
> AI models can misinterpret nuance or omit context. Ensure all compiled timelines, budgets, and operational risks are cross-referenced with source files before execution.

---

## 🛑 Limitations & Future Enhancements

### Current Limitations:
- **Scanned PDF Limitations:** The PDF parser extracts native selectable text only. It does not support OCR (optical character recognition) for scanned images or locked forms.
- **Large Context Window:** Very long documents (>100k words) are processed as a single prompt, which fits easily inside Gemini's massive context window but might benefit from local text-splitting (chunking) in production pipelines for cost control.

### Future Roadmap:
- Add OCR text extraction support using `pytesseract` or Google Document AI API.
- Support parallel analysis of multiple documents with combined comparative summaries.
- Allow users to supply their own prompt guidelines (e.g. focusing only on financial aspects).
