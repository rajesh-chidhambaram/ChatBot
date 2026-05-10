# Placement Preparation Chatbot

Simple offline placement-prep chatbot using Flask and rule-based NLP. Perfect for college assignments and interview practice.

## Overview
- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript with Font Awesome icons
- **Modules**: `chatbot/`, `interview/`, `feedback/`
- **Data**: JSON-based datasets (no database required)
- **Completely Offline**: No external APIs, works 100% offline

## Features

✅ **Main Chatbot**
- Rule-based intent recognition (keyword matching + similarity)
- Pre-defined responses for placement topics
- Topics: resume prep, HR/technical/aptitude interviews, communication, projects, GD, company prep

✅ **Mock Interview Module**
- Triggered by user typing "start mock interview"
- Serves questions sequentially (HR → Technical → Project)
- Dynamic question selection from datasets

✅ **Answer Analysis & Scoring**
- Confidence score: based on assertive language and clarity
- Communication score: based on answer length and structure
- Technical score: based on relevant keywords and depth
- Overall score: weighted average (0-10)
- Personalized feedback notes

✅ **Weak Area Detection**
- Tracks repeated low scores across sessions
- Identifies weak areas: communication, technical, confidence, problem-solving
- Recommends improvement tips

✅ **Modern UI**
- Beautiful gradient purple theme
- Font Awesome icons integration
- Quick Start buttons for common prompts
- Typing effect animation
- Chat history persistence
- Responsive design (desktop & mobile)

## Project Structure

```
chatbot/
├── app.py                          # Flask main app
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── PROMPTS_GUIDE.md               # User prompts and examples
├── test_mock.py                   # Mock interview test
│
├── chatbot/                        # Main bot module
│   ├── __init__.py
│   ├── bot.py                    # Intent matching & replies
│   └── nlp.py                    # NLP preprocessing, similarity
│
├── interview/                      # Mock interview module
│   ├── __init__.py
│   └── mock.py                   # Question serving & answer handling
│
├── feedback/                       # Scoring & analysis module
│   ├── __init__.py
│   ├── analysis.py               # Answer analysis heuristics
│   └── weakness.py               # Weak area tracking
│
├── data/                          # JSON datasets
│   ├── intents.json              # Intent → keywords → responses
│   ├── interview_questions.json  # HR/Technical/Project questions
│   └── feedback_templates.json   # Feedback templates
│
├── templates/                     # HTML templates
│   └── index.html               # Main chat UI
│
└── static/                       # Static assets
    ├── css/
    │   └── style.css            # Styles with gradient theme
    └── js/
        └── chat.js              # Frontend chat logic
```

## Setup & Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Quick Start

1. **Create virtual environment** (recommended):
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # Linux/Mac
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the app**:
```bash
python app.py
```

4. **Open in browser**:
```
http://127.0.0.1:5000
```

## Usage Guide

### General Chat

Type questions about:
- `resume tips` - Resume preparation guide
- `HR interview tips` - Common HR questions and answers
- `technical interview` - Coding and system design prep
- `aptitude practice` - Quant and logical reasoning tips
- `communication tips` - Soft skills and confidence
- And more!

### Start Mock Interview

Type or click:
- `start mock interview`
- `mock interview`
- `practice interview`

The chatbot will:
1. Ask 3 questions (HR → Technical → Project-based)
2. Wait for your detailed answer
3. Provide instant feedback with scores
4. Track weak areas
5. Show next question or completion message

### Quick Prompt Buttons

Sidebar buttons for instant access:
- 📄 **Resume Tips** - Resume preparation
- 🤝 **HR Tips** - HR interview questions
- 💻 **Tech Tips** - Technical interview prep
- 🎬 **Mock Interview** - Start mock interview

## NLP & Scoring Explanation

### Intent Recognition (NLP)
1. **Keyword Matching**: Check user input for keywords defined for each intent
2. **Fallback Similarity**: If no strong match, use sequence similarity (difflib)
3. **Threshold**: Intent matched if score ≥ 0.35
4. **Preprocessing**: Lowercase, tokenize, remove stopwords

### Answer Scoring
- **Confidence (0-10)**: Presence of "I", assertive verbs, absence of hedging words
- **Communication (0-10)**: Answer length (40+ words = 8pts, <5 words = 3pts)
- **Technical (0-10)**: Presence of technical keywords (React, Node, Python, etc.)
- **Overall**: Average of three scores, rounded to integer

### Feedback
- **Length**: "Answer is short. Try to expand with examples."
- **Clarity**: "Improve clarity and structure of your answer."
- **Technical**: "Include more technical details and keywords."
- **Positive**: "Great answer! Well structured and confident."

## Sample Usage Flow

### Example 1: General Question
```
User: "resume tips"
Bot: "For resume preparation: keep it concise (1 page if possible), 
highlight projects, include metrics, and tailor it to the job."
```

### Example 2: Mock Interview
```
User: "start mock interview"
Bot: "Tell me about yourself."
User: "I'm a final year CS student. I built a React web app with 
Node.js backend. I implemented a recommendation engine that increased 
user engagement by 25%. I'm passionate about scalable systems."
Bot: "Feedback: Confidence 8/10, Communication 8/10. 
Notes: Great answer! Well structured and confident.
Next question: What is binary search and when to use it?"
```

### Example 3: Weak Area Detection
```
After 3 similar short/vague technical answers:
Bot: "Weak Area Detected: Low technical scores detected. 
Recommendation: Practice explaining concepts using the STAR method 
and include specific technical keywords."
```

## Datasets

### intents.json
Maps user intents to keywords and responses:
```json
{
  "resume": {
    "keywords": ["resume", "cv", "format"],
    "patterns": ["How to prepare a resume"],
    "responses": ["For resume preparation: ..."]
  }
}
```

### interview_questions.json
Mock interview questions by category:
```json
{
  "hr": [
    {"question": "Tell me about yourself.", "keywords": ["experience", "role"]},
    ...
  ],
  "technical": [...],
  "project": [...]
}
```

## Technical Details

### No External Dependencies Required
- Flask (web framework only)
- No ML libraries, no APIs, no databases
- Uses Python standard library for NLP (difflib, re)

### Session Management
- Flask sessions store chat history
- Mock interview state tracked per user
- Weak areas detected during session

### Performance
- ~100ms per chat response
- Lightweight JSON data loading
- Memory efficient

## Code Quality
- Modular design (separate modules for each component)
- Well-commented with docstrings
- Clean error handling
- Type hints for clarity
- PEP 8 compliant

## Browser Compatibility
- Chrome/Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (responsive design)

## Future Enhancements
- Database for persistent user profiles
- More interview questions
- Video answer recording
- AI-powered NLP (optional, still works offline)
- Multi-language support
- Interview progress analytics

## Troubleshooting

### "Address already in use"
```bash
# Change port in app.py or kill existing process
lsof -i :5000  # Find process
kill -9 <PID>  # Kill process
```

### Chat not loading
- Clear browser cache
- Check if Flask is running on http://127.0.0.1:5000
- Check browser console for errors

### Mock interview not starting
- Type: "start mock interview" (exact phrase)
- Ensure all JSON files are in `data/` folder
- Check Python console for errors

## Files to Modify

**For adding more questions**:
- Edit `data/interview_questions.json`

**For custom intents/responses**:
- Edit `data/intents.json`

**For UI customization**:
- Edit `static/css/style.css` (colors, fonts, layout)
- Edit `templates/index.html` (structure)

**For scoring logic**:
- Edit `feedback/analysis.py` (scoring heuristics)

## License
Open source - Use freely for educational purposes

## Author Notes

This chatbot demonstrates:
✅ Rule-based NLP without ML  
✅ Clean Python architecture  
✅ Modern web UI with vanilla JS  
✅ Offline-first design  
✅ College assignment ready  

Perfect for learning Flask, NLP basics, and web development fundamentals.

---

**Happy practicing! Good luck with your placements! 🚀**

#   C h a t B o t  
 