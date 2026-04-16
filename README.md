# 🤖 AI Resume Screening System with Tracing

## 📌 Project Overview

This project is an AI-powered Resume Screening System that evaluates candidates based on a given job description. It uses LangChain pipelines and Groq LLM to extract skills, match them with job requirements, assign a score, and generate explainable insights.

---

## 🚀 Features

* Resume Skill Extraction (Skills, Experience, Tools)
* Intelligent Matching with Job Description
* Automated Scoring (0–100)
* Explainable AI Output (Strengths & Weaknesses)
* LangSmith Tracing for debugging & monitoring

---

## 🧠 Pipeline Flow

Resume → Extract → Match → Score → Explain

---

## 🛠️ Tech Stack

* Python
* LangChain
* Groq (LLM)
* LangSmith (Tracing)
* Prompt Engineering

---

## 📂 Project Structure

```
AI-Resume-Screening-System/
│
├── chains/
├── prompts/
├── data/
├── screenshots/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```
git clone https://github.com/T-Sid-1025/AI-Resume-Screening-System.git
cd AI-Resume-Screening-System
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Setup Environment Variables

Create `.env` file:

```
GROQ_API_KEY=your_api_key
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=resume-screening
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
```

### 4. Run Project

```
python main.py
```

---

## 📊 Output Example

* Match Score
* Matched Skills
* Missing Skills
* Explainable Justification

---

## 📸 Screenshots

Includes LangSmith tracing showing full pipeline execution.

---

## 🎯 Learning Outcomes

* Built modular LLM pipelines
* Implemented explainable AI system
* Used LangSmith for tracing & debugging
* Applied prompt engineering techniques

---

## 🔗 GitHub Repository

https://github.com/T-Sid-1025/AI-Resume-Screening-System
