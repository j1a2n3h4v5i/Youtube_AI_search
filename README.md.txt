# 🎥 AI YouTube Research Assistant

An AI-powered web application that helps users **search YouTube videos, extract key insights, and generate notes & questions** automatically.

---

## 🚀 Project Overview

This project allows users to enter a topic and retrieve relevant YouTube videos.
It then extracts transcripts (if available) and generates:

* ⏱ Key timestamps
* 📘 Short notes (summary)
* ❓ Practice questions

The goal is to make **learning from YouTube faster and smarter** using AI techniques.

---

## ✨ Features

* 🔍 Search YouTube videos by topic
* 🎥 Display video links
* ⏱ Extract important transcript segments
* 📘 Generate concise notes
* ❓ Auto-generate questions for learning
* ⚠ Automatically skips videos without captions

---

## 🧠 System Design

```
User Input (Topic)
        ↓
YouTube Search API
        ↓
Fetch Videos
        ↓
Extract Transcript
        ↓
Process Text
        ↓
Generate Notes & Questions
        ↓
Display Results (Streamlit UI)
```

---

## 🛠 Tech Stack

* Python
* Streamlit (UI)
* YouTube Data API v3
* youtube-transcript-api
* Sentence Transformers (for semantic understanding)

---

## 📦 Installation

1. Clone the repository:

```
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

2. Install dependencies:

```
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create a `.env` file and add your API key:

```
YOUTUBE_API_KEY=your_api_key_here
```

Update your code to load it securely.

---

## ▶️ Run the App

```
streamlit run app.py
```

Then open:

```
http://localhost:8501
```

---

## 📂 Project Structure

```
project/
 ├── app.py
 ├── requirements.txt
 ├── .env
 └── README.md
```

---

## 🔒 Security Note

* Do NOT upload your API key to GitHub
* Use `.env` and `.gitignore` to protect secrets

---

## 📌 Use of AI / ML

* Transcript processing
* Semantic understanding of text
* Content summarization
* Question generation

---

## 🚀 Future Improvements

* Add Endee vector database integration
* Enable semantic search across videos
* Chat with video content
* Improve AI-generated summaries using LLMs
* Add clickable timestamps

---

## 📸 Demo (Optional)

*Add screenshots or GIFs here*

---

## 👩‍💻 Author

Your Name

---

## ⭐ Acknowledgment

* YouTube Data API
* Streamlit
* Open-source AI libraries

---
