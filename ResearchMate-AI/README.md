# 🔬 ResearchMate AI

> **Your personal AI-powered research paper assistant.**  
> Upload any academic PDF and instantly get summaries, key findings, keywords, citations, and a paper-aware Q&A engine — all powered by Google Gemini 2.5 Flash.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📄 **PDF Upload** | Upload any research paper (standard text-based PDF) |
| 📋 **Executive Summary** | Concise 300-word academic summary |
| 🔍 **Key Findings** | 5–10 most important results extracted automatically |
| 🏷️ **Keyword Extraction** | Top 15 domain-specific keywords as visual tags |
| 📎 **Citation Generator** | APA 7th & MLA 9th edition citations with copy-to-clipboard |
| 💬 **Grounded Q&A** | Ask any question — answered strictly from the paper |

---

## 🖥️ Screenshots

> _Add screenshots of your running app here._

| Upload & Overview | Summary Tab | Q&A Tab |
|---|---|---|
| _(screenshot)_ | _(screenshot)_ | _(screenshot)_ |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.12+
- A free [Google AI Studio](https://aistudio.google.com/app/apikey) API key

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ResearchMate-AI.git
cd ResearchMate-AI

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Open .env and add your GOOGLE_API_KEY
```

### Running the App

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## ⚙️ Environment Variables

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | Your Google Gemini API key (free tier supported) |

Get your key at: [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

---

## 📁 Project Structure

```
ResearchMate-AI/
│
├── app.py                      # Main Streamlit application
│
├── modules/
│   ├── __init__.py
│   ├── pdf_reader.py           # PDF text & metadata extraction (PyMuPDF)
│   ├── summarizer.py           # Summary + key findings via Gemini
│   ├── keyword_extractor.py    # Top-15 keyword extraction via Gemini
│   ├── citation_generator.py   # APA & MLA citation formatting
│   └── qa_engine.py            # Grounded Q&A via Gemini
│
├── assets/                     # Static assets (logos, icons)
├── sample_papers/              # Example PDFs for testing
│
├── .env.example                # Environment variable template
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

- **Frontend/Backend**: [Streamlit](https://streamlit.io/)
- **PDF Processing**: [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/)
- **AI Model**: [Google Gemini 2.5 Flash](https://ai.google.dev/)
- **Environment**: [python-dotenv](https://pypi.org/project/python-dotenv/)

---

## 📖 Usage Guide

1. **Upload** a PDF research paper using the sidebar uploader.
2. The app automatically reads and processes the paper.
3. Navigate through the tabs:
   - **Summary** — Read the executive summary.
   - **Key Findings** — Review the numbered findings list.
   - **Keywords** — Explore domain keywords as tag chips.
   - **Citations** — Auto-generate or manually input APA/MLA citations.
   - **Ask Questions** — Type any question; the AI answers from the paper only.

> **Note:** Very large PDFs (100+ pages) are truncated to the first ~100 pages for API efficiency.

---

## 🔮 Future Improvements

- **Multi-paper comparison** — Upload two papers and compare methodologies side by side.
- **Literature review generator** — Auto-draft a literature review from multiple papers.
- **Research trend analysis** — Detect trending topics across a batch of papers.
- **Semantic search** — Search for specific concepts across the full paper text.
- **Paper recommendation engine** — Suggest related papers based on extracted keywords.

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](https://choosealicense.com/licenses/mit/)

---

<div align="center">
  Built with ❤️ using Streamlit & Google Gemini · Perfect for Data Science portfolios
</div>
