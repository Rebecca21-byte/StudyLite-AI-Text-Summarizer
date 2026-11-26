# StudyLite – AI-Powered Text Summarizer for Students

StudyLite is a beginner-friendly university mini-project built with **HTML, CSS, JavaScript, Python (Flask), and the OpenAI API**. It helps students convert lengthy textbook paragraphs and lecture notes into clear, easy-to-understand summaries.

## Folder Structure

```text
AI_Text_Summarizer/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── sample_text.txt
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Quick Start

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your OpenAI API key:
   ```bash
   cp .env.example .env
   ```
4. Run the Flask server:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in Google Chrome.
