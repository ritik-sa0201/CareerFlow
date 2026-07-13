<h1 align="center">
  <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Travel%20and%20places/Rocket.png" width="40" />
  CareerFlow
</h1>

<p align="center">
  <strong>AI-Powered Multi-Agent Campus Outreach Automation Platform</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" />
  <img src="https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi" />
  <img src="https://img.shields.io/badge/LangGraph-FF6B35?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Groq-000000?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" />
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square" />
  <img src="https://img.shields.io/badge/LLM-Llama_3.2-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/Made%20by-Ritik%20Saini-blue?style=flat-square" />
</p>

<p align="center">
  <em>Parse job portals → Discover recruiter emails → Research companies → Generate personalized outreach → Send — all automated.</em>
</p>

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [LangGraph Workflow](#-langgraph-workflow)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Setup Guide](#-setup-guide)
- [Usage Workflows](#-usage-workflows)
- [Dashboard Features](#-dashboard-features)
- [Security Notes](#-security-notes)
- [Future Improvements](#-future-improvements)
- [Use Cases](#-use-cases)
- [What This Project Demonstrates](#-what-this-project-demonstrates)
- [Author](#-author)
- [License](#-license)

---

## 🧭 Overview

**CareerFlow** is a full-stack AI workflow automation platform built for placement and internship outreach. It combines multi-agent LangGraph pipelines, LLMs via Groq, and Gmail SMTP to automate the entire recruiter outreach process — from HTML parsing to personalized email delivery.

```
Parse Job Portal HTML  →  Discover Recruiter Emails  →  Research Company
         ↓                                                       ↓
  Generate AI Email   ←────────────────────────────────────────←
         ↓
  Human-in-the-Loop Editing  →  Send via Gmail SMTP
```

---

## ✨ Features

### 🌐 Job Portal HTML Parsing

- Supports **Naukri**, **Foundit**, and **Internshala**
- Extracts company names, job titles, and recruiter information from raw HTML

### 🤖 Multi-Agent LangGraph Workflow

Modular AI pipeline with parallel LangGraph execution:

| Agent | Responsibility |
|---|---|
| Portal Detector | Identifies the source portal |
| HTML Scraper | Extracts structured data from HTML |
| Recruiter Email Search | Discovers HR/recruiter emails via Google |
| Company Research | Fetches company context for personalization |
| Email Filter | Cleans, ranks, and deduplicates emails |
| AI Email Generator | Writes personalized outreach using an LLM |

### 🔍 Recruiter Email Discovery

- Powered by **Serper API** + Google Search
- Finds HR, recruiter, careers, and hiring emails
- Includes email cleaning, spam filtering, and ranking

### 🧠 AI Personalized Outreach

- Uses **Groq** (Llama 3.2)
- Context-aware email generation using company research
- Generates cold emails, internship applications, and placement outreach

### 📄 CSV Outreach Workflow

Upload a recruiter CSV and bulk-generate personalized emails:

```csv
company_name,hr_name,email,position
Google,Rahul,rahul@google.com,SWE Intern
Microsoft,Priya,priya@microsoft.com,SDE Intern
```

### 📬 Gmail SMTP Integration

- Send emails directly from the dashboard
- Attach resume and portfolio files
- Editable recipient, subject, and body before sending

### 📊 Modern Dashboard

- Live workflow logs with real-time status updates
- Accordion UI, workflow tabs, search & filter
- Copy buttons, send mail buttons, attachment uploads

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│              React Frontend              │
│  Dashboard │ HTML Workflow │ CSV Upload  │
└─────────────────┬─────────────────────────┘
                   │ HTTP / REST
┌─────────────────▼─────────────────────────┐
│              FastAPI Backend               │
│  Routes │ Services │ Parsers │ Models      │
└─────────────────┬─────────────────────────┘
                   │
┌─────────────────▼─────────────────────────┐
│         LangGraph Workflow Engine          │
│                                             │
│  ┌───────────────────────────────────────┐ │
│  │  Portal Detection Agent                │ │
│  │  HTML Scraper Agent                    │ │
│  │  Recruiter Email Search Agent          │ │
│  │  Company Research Agent                │ │
│  │  Email Filter Agent                    │ │
│  │  AI Email Generator Agent               │ │
│  └───────────────────────────────────────┘ │
└──────┬──────────────────────────┬───────────┘
       │                          │
┌──────▼──────┐            ┌──────▼──────┐
│  Groq LLM   │            │ Serper API  │
│ (Llama 3.2) │            │  (Google)   │
└─────────────┘            └──────┬──────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │         Gmail SMTP           │
                    │  Direct email delivery with  │
                    │  resume/portfolio attachments│
                    └───────────────────────────────┘
```

---

## 🧠 LangGraph Workflow

```
[START]
   │
   ▼
[Portal Detection] ──────► Detects: Naukri / Foundit / Internshala
   │
   ▼
[HTML Parsing] ───────────► Extracts: Companies, Job Titles
   │
   ├───────────────────────────────────────┐
   ▼                                       ▼
[Recruiter Discovery]                [Company Research]
Google + Serper API                  Company Overview
   │                                       │
   └───────────────┬───────────────────────┘
                    ▼
          [Email Filter & Merge]
     Clean • Rank • Merge Parallel Results
                    │
                    ▼
   [AI Email Generation via Groq + LangChain]
                    │
                    ▼
       [Human-in-the-Loop] ──────► Edit Recipient / Subject / Body
                    │
                    ▼
       [Gmail SMTP Send] ────────► Deliver with Resume Attachment
                    │
                    ▼
                 [END]
```

Each step is a discrete, replaceable LangGraph node — making the pipeline fully modular and extensible.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | React, React Router, Tailwind CSS |
| **Backend** | FastAPI, Python, Uvicorn |
| **AI Workflow** | LangGraph |
| **LLM** | Groq (Llama 3.2 3B) |
| **Search API** | Serper API |
| **Email** | Gmail SMTP |

---

## 📂 Project Structure

```
CareerFlow/
│
├── backend/
│   ├── app/
│   │   ├── agents/          # LangGraph agent definitions
│   │   ├── graph/           # Workflow graph construction
│   │   ├── routes/          # FastAPI route handlers
│   │   ├── services/        # Business logic & integrations
│   │   ├── parsers/         # HTML portal parsers
│   │   ├── models/          # Pydantic data models
│   │   └── main.py          # FastAPI app entrypoint
│   │
│   ├── sample.html          # Paste job portal HTML here
│   ├── temp_uploads/        # Temporary file storage
│   ├── requirements.txt
│   └── .env                 # Environment variables (not committed)
│
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Dashboard, HTML, CSV pages
│   │   └── App.jsx          # Root component & routing
│   │
│   └── package.json
│
└── README.md
```

---

## ⚙️ Setup Guide

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/CareerFlow.git
cd CareerFlow
```

### 2. Set Up the Backend

```bash
cd backend
pip install -r requirements.txt
```

### 3. Get a Groq API Key

Create a Groq API key at [console.groq.com/keys](https://console.groq.com/keys).

### 4. Configure Environment Variables

Create `backend/.env`:

```env
SERPER_API_KEY=your_serper_api_key
GROQ_API_KEY=your_groq_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=CareerFlow
LANGSMITH_API_KEY=your_langsmith_api_key
EMAIL_ADDRESS=yourgmail@gmail.com
EMAIL_APP_PASSWORD=your_gmail_app_password
```

### 5. Gmail SMTP Setup

1. Enable **2-Step Verification** → [Google Account → Security](https://myaccount.google.com/security)
2. Generate an **App Password** → [Google Account → App Passwords](https://myaccount.google.com/apppasswords)
3. Use the generated 16-character password as `EMAIL_APP_PASSWORD` in `.env`

> ⚠️ Never use your regular Gmail password. App Passwords are required.

### 6. Run the Backend

```bash
uvicorn app.main:app --reload
# Runs at http://localhost:8000
```

### 7. Set Up and Run the Frontend

```bash
cd frontend
npm install
npm run dev
# Runs at http://localhost:5173
```

---

## 🖥️ Usage Workflows

### 🌐 HTML Workflow (Job Portal Scraping)

1. Open Naukri / Foundit / Internshala in your browser
2. Right-click → **View Page Source** → copy all HTML
3. Paste it into `backend/sample.html`
4. Open the dashboard at [http://localhost:5173](http://localhost:5173)
5. Click **Generate Emails**
6. Review → Edit → Send

### 📄 CSV Workflow (Bulk Outreach)

1. Prepare a CSV file with columns: `company_name, hr_name, email, position`
2. Upload it via the dashboard's CSV tab
3. Customize the AI prompt (optional)
4. Click **Generate Emails**
5. Edit individual emails as needed
6. Attach a resume → Send

---

## 📊 Dashboard Features

| Feature | Description |
|---|---|
| **Live Workflow Logs** | Real-time updates from portal detection to email generation |
| **Accordion UI** | Expandable email cards per recruiter |
| **Human-in-the-Loop** | Edit recipient, subject, and body before sending |
| **Attachment Upload** | Attach a resume or portfolio per email |
| **Copy Buttons** | One-click copy of any generated email |
| **Send Buttons** | Direct Gmail SMTP sending from the UI |
| **Search & Filter** | Filter results by company or position |

---

## 🔐 Security Notes

- Never commit your `.env` file — add it to `.gitignore`
- Never expose your `SERPER_API_KEY` or `EMAIL_APP_PASSWORD` publicly
- Use Gmail **App Passwords only** — never your personal account password
- Exclude `temp_uploads/` from version control

```gitignore
# Add to .gitignore
backend/.env
backend/temp_uploads/
```

---

## 🚀 Future Improvements

- [ ] Streaming LLM responses in the UI
- [ ] Auto email campaign scheduling
- [ ] Recruiter CRM with contact history
- [ ] PostgreSQL for persistent storage
- [ ] User authentication & multi-user support
- [ ] Background task queues (Celery / Redis)
- [ ] Analytics dashboard (open rates, responses)
- [ ] Follow-up email agents
- [ ] Vector database memory (RAG for company context)
- [ ] Cloud deployment (Docker + Railway / Render)

---

## 🧪 Use Cases

- 🎓 **Campus Placement Outreach** — bulk personalized emails to recruiters
- 🏢 **Internship Applications** — cold outreach to startup & corporate HRs
- 🤝 **Recruiter Networking** — professional first-touch emails
- 💼 **Freelance Pitching** — customized client outreach at scale
- 🚀 **Startup Outreach** — target hiring managers with company-specific context

---

## 🎯 What This Project Demonstrates

| Skill | Application |
|---|---|
| AI Workflow Orchestration | LangGraph multi-agent pipelines |
| LLM Integration | Groq + Llama 3.2 |
| Backend Engineering | FastAPI, async Python |
| Frontend Engineering | React, Tailwind CSS |
| Prompt Engineering | Context-aware email generation |
| Email Automation | Gmail SMTP with attachments |
| Web Scraping | HTML parsing for job portals |
| API Integration | Serper API for recruiter discovery |

---

## 👨‍💻 Author

<p align="center">
  <strong>Ritik Saini</strong><br/>
  IIIT Bhubaneswar
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/ritik-sa0201/"><img src="https://img.shields.io/badge/LinkedIn-Connect-blue?style=for-the-badge&logo=linkedin" /></a>
  <a href="https://github.com/ritik-sa0201"><img src="https://img.shields.io/badge/GitHub-Follow-black?style=for-the-badge&logo=github" /></a>
</p>

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>⭐ If CareerFlow helped you land an opportunity, star this repo and share it!</strong><br/>
  <em>Built with React · FastAPI · LangGraph · Groq · Serper API · Gmail SMTP</em>
</p>
