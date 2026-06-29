# 🎂 Happy Birthday Card Deck

An interactive birthday-themed web experience featuring collectible character cards with personalized birthday messages. Users can flip character cards, select their favorites, and reveal custom birthday wishes displayed in a beautifully styled popup panel.
I made this for my best friend for her birthday.
## Features

* Interactive tarot-style character cards
* Smooth 3D card flip animation on hover
* Personalized birthday messages for each character
* Custom backgrounds for every message panel
* Character-specific text and title styling
* Responsive design for desktop, tablet, and mobile devices
* Animated popup message system
* Birthday-themed landing page

## Included Characters

* Sylus
* Scar
* Blade
* Neuvillette
* Wriothesley
* Nightwing
* Zuko
* Dan Heng

Each character contains a unique birthday message and customized visual theme.

##  Technologies Used

* HTML5
* CSS3
* JavaScript (Vanilla JS)

No external frameworks or libraries are required.

## How It Works

1. Open the birthday card deck.
2. Browse the available character cards.
3. Hover over a card to reveal its back side.
4. Click a card to open its personalized birthday message.
5. Click the same card again to close the message.

---

# 📚 ResearchMate AI

> An AI-powered research assistant that summarizes academic papers, extracts key findings, identifies keywords, generates citations, and answers questions—all from a single uploaded PDF.

ResearchMate AI helps students, researchers, and professionals understand research papers faster by combining PDF processing with Google's Gemini API. Simply upload a research paper and let the application generate an executive summary, extract important insights, identify keywords, create citations, and answer questions based solely on the uploaded document.

## ✨ Features

* Upload any research paper in PDF format
* Generate concise AI-powered summaries
* Extract key findings automatically
* Identify important keywords
* Generate citations (APA & MLA)
* Ask questions about the uploaded paper
* Modern glassmorphism interface
* Built with Streamlit for an interactive experience

## 🛠️ Tech Stack

### Frontend

* Streamlit
* HTML/CSS
* Custom CSS Styling

### Backend

* Python

### AI

* Google Gemini API

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/ResearchMate-AI.git
```

Move into the project

```bash
cd ResearchMate-AI
```

Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GOOGLE_API_KEY=your_api_key_here
```

Run the application

```bash
streamlit run app.py
```

## 💡 How It Works

1. Upload a PDF research paper.
2. The application extracts the document text.
3. Gemini analyzes the paper.
4. The application generates:

   * Executive Summary
   * Key Findings
   * Keywords
   * Citations
5. Users can ask questions about the uploaded paper using the Q&A interface.

## 📌 Future Improvements

* Support multiple PDFs
* Semantic document search
* Research paper comparison
* PDF highlighting
* Export summaries as PDF
* BibTeX citation support
* Chat history persistence
* Dark/Light theme toggle

