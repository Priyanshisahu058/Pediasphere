# 👶 PediaSphere — Decoupled AI & Analytics Pediatric Healthcare Platform

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Groq LPU](https://img.shields.io/badge/Groq%20LPU-Sub--100ms-orange.svg)](https://groq.com/)
[![Firebase](https://img.shields.io/badge/Firebase-v10.7.1-FFCA28.svg)](https://firebase.google.com/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analytics-150458.svg)](https://pandas.pydata.org/)
[![Matplotlib/Seaborn](https://img.shields.io/badge/Matplotlib%2FSeaborn-Visualizations-11557c.svg)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**PediaSphere** is a modern, high-performance pediatric healthcare and child monitoring platform. It combines a decoupled **FastAPI** Python backend, high-speed **Groq LPU AI inference** (<100ms latency), dynamic **Matplotlib/Seaborn & Pandas analytics**, standardized **Firebase SDK v10.7.1** authentication, and interactive web tools for child immunization tracking, nutrition management, smart shopping discovery, and teleconsultation.

---

## 📸 Platform Screenshots & Demo Gallery

### 1. Landing Page & Product Features
![PediaSphere Landing Page](assets/screenshots/landing_page.png)

---

### 2. Parent Dashboard & Matplotlib/Seaborn Analytics
![Parent Dashboard & Analytics](assets/screenshots/parent_dashboard.png)

---

### 3. AI Shopping Guide & Product Recommendation Engine
![AI Shopping Guide](assets/screenshots/shopping_guide.png)

---

### 4. Interactive Immunization Tracker (IAP Guidelines)
![Vaccination Tracker](assets/screenshots/vaccination_tracker.png)

---

### 5. Teleconsultation Directory & Medical Guidance
![Teleconsultation](assets/screenshots/teleconsultation.png)

---

### 6. Interactive OpenAPI (Swagger) Documentation
![FastAPI OpenAPI Docs](assets/screenshots/api_documentation.png)

---

## ✨ Key Features & Technical Highlights

### 🤖 1. Decoupled Groq LPU AI Service (`<100ms` Inference Latency)
- **High-Speed Pediatric Guidance**: Asynchronous integration with Groq's LPU hardware architecture for instant pediatric health responses.
- **AI Shopping Assistant**: Personalized product recommendations filtered by child age group, product category, and budget range.
- **Smart Vaccination Advisor**: Context-aware guidance based on child age in months and completed vaccine history.
- **Latency Benchmarking**: Includes real-time `performance.now()` in browser JS and server-side `time.perf_counter()` metrics.

### 📊 2. Pandas & Matplotlib/Seaborn Data Analytics Engine
- **Weight Growth Trends**: Aggregates child growth records with Pandas DataFrames and renders smooth Matplotlib trend charts returned as Base64 PNGs.
- **Nutrient Intake Breakdown**: Visualizes calorie and protein consumption per meal using Seaborn bar/line overlays.
- **Vaccination Completion Timeline**: Visual status chart tracking completed vs. upcoming vaccines.

### 💉 3. Comprehensive Immunization Tracker
- Aligned with **Indian Academy of Pediatrics (IAP)** schedule guidelines.
- Dynamic timeline filtering by age milestone (At Birth, 6 Weeks, 10 Weeks, 14 Weeks, 6 Months, etc.).
- Automated status indicators for **Completed**, **Upcoming**, and **Overdue** vaccines.

### 🔐 4. Standardized Firebase SDK v10.7.1 Security Architecture
- Centralized configuration in `js/firebase_config.js` across all authentication and application scripts (`login.js`, `signup.js`, `dashboard.js`, `immunisation.js`).
- Row-level security rules enforcing strict user data isolation in Firestore.

### ⚡ 5. Single-Port Static & API Serving
- Single command execution using FastAPI's `StaticFiles` mounting, serving both backend REST APIs (`http://localhost:8000/api/...`) and the web application (`http://localhost:8000/app/...`) without CORS complexity.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Client ["Browser Frontend (Single-Port Serving)"]
        UI["Web Interfaces<br/>HTML5 / Vanilla JS / CSS3"]
        FB_JS["Firebase JS SDK v10.7.1<br/>Auth & Direct Firestore"]
    end

    subgraph Backend ["FastAPI Python Backend (Port 8000)"]
        API["FastAPI Routes<br/>/api/chat, /api/analytics, /api/health-records"]
        AIService["AI Service<br/>Groq LPU Inference (Sub-100ms)"]
        AnalyticsEngine["Analytics Engine<br/>Pandas + Matplotlib / Seaborn Base64"]
        FB_Admin["Firebase Admin & Service Layer"]
    end

    subgraph External ["External Services"]
        GroqCloud["Groq Cloud LPU API<br/>(Llama 3 Models)"]
        Firestore["Google Cloud Firestore"]
    end

    UI -->|HTTP Requests| API
    UI -->|Auth Tokens & Realtime Sync| FB_JS
    FB_JS <--> Firestore
    API --> AIService
    API --> AnalyticsEngine
    API --> FB_Admin
    AIService <-->|Sub-100ms API| GroqCloud
    FB_Admin <--> Firestore
```

---

## 📁 Repository Directory Structure

```
Pediasphere/
├── assets/
│   └── screenshots/              # High-resolution platform screenshots
│       ├── landing_page.png
│       ├── parent_dashboard.png
│       ├── shopping_guide.png
│       ├── vaccination_tracker.png
│       ├── teleconsultation.png
│       └── api_documentation.png
├── backend/                      # Decoupled FastAPI Python Backend
│   ├── main.py                   # Entry point, CORS & static mounting
│   ├── requirements.txt          # Python dependencies
│   ├── .env.example              # Environment variables template
│   ├── routes/
│   │   ├── chat.py               # Groq AI endpoint routes
│   │   ├── health_records.py     # Child health records CRUD routes
│   │   └── analytics.py          # Matplotlib/Seaborn chart routes
│   └── services/
│       ├── ai_service.py         # Groq LPU API client & latency tracker
│       ├── firebase_service.py   # Firestore SDK & mock fallback service
│       └── analytics_service.py  # Pandas & chart rendering engine
├── js/
│   └── firebase_config.js        # Standardized Firebase v10.7.1 configuration
├── index.html                    # Landing page
├── dashboard.html                # Parent dashboard & analytics display
├── dashboard.js                  # Dashboard controller & chart fetcher
├── shopping_guide.html           # AI Shopping Assistant interface
├── immunisation.html             # Vaccination schedule tracker
├── immunisation.js               # Vaccination timeline manager
├── dietchart.html                # Meal generator page
├── dietgenerator.js              # Meal generator logic
├── consult.html                  # Teleconsultation directory
├── health_devices.html           # Medical devices guide
├── login.html / login.js         # Authentication page & script
├── signup.html / signup.js       # User registration page & script
└── README.md                     # Project documentation
```

---

## 🚀 Quick Setup & Installation Guide

### Prerequisites
- **Python**: `3.11` or higher
- **Git**: Installed on your system
- **Groq API Key**: (Optional for live LLM responses; fallback mock data included automatically)

### Step 1: Clone Repository & Checkout Branch
```bash
git clone https://github.com/Priyanshisahu058/Pediasphere.git
cd Pediasphere
git checkout refactor/backend-integration
```

### Step 2: Set Up Python Virtual Environment & Install Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
.\venv\Scripts\activate

# Activate on Linux/macOS
source venv/bin/activate

# Install requirements
pip install -r backend/requirements.txt
```

### Step 3: Configure Environment Variables (Optional)
Copy `.env.example` to `.env` inside `backend/`:
```bash
cp backend/.env.example backend/.env
```
Set your `GROQ_API_KEY`:
```env
GROQ_API_KEY=gsk_your_actual_groq_api_key_here
```

### Step 4: Run FastAPI Single-Port Server
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

### Step 5: Open Application in Browser
- **Live Web Application**: [http://127.0.0.1:8000/app/index.html](http://127.0.0.1:8000/app/index.html)
- **Parent Dashboard**: [http://127.0.0.1:8000/app/dashboard.html](http://127.0.0.1:8000/app/dashboard.html)
- **Interactive API Documentation**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🔌 API Endpoint Reference Table

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Server health check endpoint |
| `POST` | `/api/chat` | Groq LPU pediatric advice chatbot (`message`, `history`) |
| `POST` | `/api/chat/shopping-guide` | Groq product recommendations (`age_group`, `category`, `budget`) |
| `POST` | `/api/chat/vaccination-guidance` | Groq vaccination guidance (`child_age_months`, `history`) |
| `GET` | `/api/analytics/weight-trend/{user_id}` | Matplotlib weight growth trend chart (Base64 PNG) |
| `GET` | `/api/analytics/nutrition-breakdown/{user_id}` | Seaborn calorie/protein intake breakdown (Base64 PNG) |
| `GET` | `/api/analytics/vaccination-timeline/{user_id}` | Seaborn vaccination status timeline (Base64 PNG) |
| `GET` | `/api/health-records/{user_id}` | Fetch user health records from Firestore |
| `POST` | `/api/health-records` | Store user health record in Firestore |

---

## 🔒 Firestore Security Rules Verification

To ensure security rule compliance in production, publish the following rules in your [Firebase Console](https://console.firebase.google.com/):

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
    match /health_records/{recordId} {
      allow read, write: if request.auth != null && resource.data.userId == request.auth.uid;
      allow create: if request.auth != null && request.resource.data.userId == request.auth.uid;
    }
    match /children/{childId} {
      allow read, write: if request.auth != null && resource.data.parentId == request.auth.uid;
      allow create: if request.auth != null && request.resource.data.parentId == request.auth.uid;
    }
  }
}
```

---

## 📄 License
Distributed under the **MIT License**. See `LICENSE` for more details.

---

**Developed with ❤️ for Pediatric Healthcare Excellence.**
