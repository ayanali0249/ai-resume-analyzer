# 🤖 AI Resume Analyzer

An advanced AI-powered Resume Analyzer built using Python, Streamlit, NLP, and MySQL.  
This project helps users analyze resumes, extract skills, calculate ATS match scores, compare resumes with job roles, and generate professional PDF reports.

Designed with authentication, email verification, resume history tracking, and intelligent skill matching for a complete recruitment-focused experience.

---

# 🚀 Features

## 🔐 Authentication System
- User Signup & Login
- Secure Password Hashing
- Email Verification System
- OTP Verification Support
- Logout Functionality
- Account Management

## 📄 Resume Analysis
- Upload Resume Files
- PDF, DOCX, DOC, TXT Support
- Automatic Resume Text Extraction
- Skill Extraction using NLP
- ATS Match Score Calculation
- Job Role Matching
- Missing Skills Detection

## 📊 Smart Insights
- Resume Skill Analysis
- Match Score Breakdown
- Matched Skills Visualization
- Missing Skills Suggestions
- Role-Based Skill Comparison

## 📥 PDF Report Generation
- Professional Resume Analysis Report
- Downloadable PDF Reports
- ATS Summary
- Skills Overview

## 👤 User Dashboard
- Resume History Tracking
- Account Settings
- Email Update Option
- Delete Account Feature

## 🎨 UI Features
- Clean Streamlit Interface
- Responsive Dashboard
- Interactive Skill Badges
- Smooth User Experience

---

# 🛠️ Tech Stack

## 💻 Programming & Backend
- Python
- Streamlit
- SQLAlchemy
- MySQL

## 🧠 AI / NLP
- spaCy
- NLP-based Skill Extraction
- Resume Parsing
- ATS Matching Logic

## 📄 File Processing
- PyPDF2
- python-docx

## 🔐 Authentication & Security
- Werkzeug Security
- Password Hashing
- Email Verification
- OTP Authentication

## 📊 Reporting
- Custom PDF Report Generator

---

# 📂 Project Structure

```bash
AI-Resume-Analyzer/
│
├── app.py
├── config.py
├── init_db.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── database/
│   ├── db.py
│   ├── models.py
│
├── parser/
│   ├── resume_parser.py
│   ├── skill_matcher.py
│
├── utils/
│   ├── similarity.py
│   ├── pdf_generator.py
│   ├── email_verifier.py
│
├── data/
│   ├── skill_keywords.txt
│   ├── job_descriptions.json
│
├── reports/
│
└── uploads/
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/ayanali0249/ai-resume-analyzer.git
```

---

## 2️⃣ Open Project Folder

```bash
cd ai-resume-analyzer
```

---

## 3️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🗄️ Database Setup

## Create MySQL Database

```sql
CREATE DATABASE resume_analyzer;
```

Update your MySQL credentials inside:

```bash
config.py
```

---

## Initialize Database

```bash
python init_db.py
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

The application will run on:

```bash
http://localhost:8501
```

---

# 📸 Application Features Preview

## 🔐 Authentication
- Login
- Signup
- Email Verification
- OTP Verification

## 📄 Resume Upload
- Upload Resume
- Extract Skills
- Match Job Roles

## 📊 ATS Analysis
- Match Percentage
- Matched Skills
- Missing Skills

## 📥 PDF Reports
- Download Analysis Report

---

# 🌟 Future Improvements

- AI Resume Suggestions
- GPT-based Resume Optimization
- Resume Ranking System
- Interview Question Generator
- AI Career Recommendations
- Dark Mode UI
- Admin Dashboard
- Recruiter Portal

# 📬 Contact

## 📧 Email
ayanali0249@gmail.com

## 🔗 LinkedIn
https://linkedin.com/in/ayanali0249

## 💻 GitHub
https://github.com/ayanali0249

## 🌐 Portfolio
https://ayan-ali-0249.netlify.app

## 📸 Instagram
https://instagram.com/ayanali_0249

<p align="center">
  Built with ❤️ and AI Innovation by <strong>Ayan Ali</strong>
</p>
