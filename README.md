# 🛡️ Bug Bounty & Security Audit Platform

[![React](https://img.shields.io/badge/React-18.3-blue?logo=react&logoColor=white)](https://react.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Python-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Monaco Editor](https://img.shields.io/badge/Monaco_Editor-VS_Code_Core-007ACC?logo=visualstudiocode&logoColor=white)](https://microsoft.github.io/monaco-editor/)
[![TailwindCSS](https://img.shields.io/badge/TailwindCSS-Cyberpunk_Dark-38B2AC?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![License: Proprietary](https://img.shields.io/badge/License-Proprietary_All_Rights_Reserved-red.svg)](LICENSE)

An interactive, gamified cybersecurity vulnerability assessment and bug bounty platform. Features an in-browser VS Code (Monaco) code editor, live exploit missions, test execution pipelines, and a "Bug Coins" bounty reward system.

---

## 📐 System Architecture

```mermaid
flowchart TD
    subgraph Frontend_Layer ["Interactive Client (React + Monaco)"]
        UI["Mission Selector (Admin Bypass, Logic Flaws)"]
        IDE["Monaco In-Browser Code Editor"]
        Term["Live Terminal Console & Exploit Feedback"]
        Economy["Bug Coins Balance & Trophy Engine"]
    end

    subgraph Backend_Engine ["Vulnerability Verification (FastAPI)"]
        API["FastAPI REST Endpoint (/submit)"]
        Pydantic["CodeSubmission Schema Validation"]
        Sandbox["Static Analysis & Code Verification Engine"]
    end

    UI --> IDE
    IDE -->|Submit Exploit Patch| API
    API --> Pydantic
    Pydantic --> Sandbox
    Sandbox -->|Execution Verdict & XP Rewards| Economy
    Sandbox -->|Standard Output & Logs| Term
```

---

## 🌟 Key Features

1. **Integrated In-Browser IDE:**
   - Powered by Microsoft's **Monaco Editor** (the engine behind VS Code) with syntax highlighting, auto-indentation, and dark cyberpunk themes.

2. **Gamified Security Missions:**
   - **Mission #42: Admin Login Bypass** — Analyze authentication vulnerability logic where user input bypasses role checks.
   - **Mission #88: E-commerce Discount Logic Flaw** — Uncover precision rounding and integer synchronization bugs causing free checkouts.

3. **Gamified Bounty Economy:**
   - Real-time **Bug Coins** balance updates upon successfully solving security missions and patching exploits.

4. **FastAPI Backend Execution Pipeline:**
   - Python FastAPI server providing cross-origin (CORS) sandbox execution endpoints for instant code evaluations.

---

## 📁 Repository Structure

```text
bug-bounty-platform/
├── backend/
│   ├── main.py              # FastAPI server & evaluation endpoints
│   └── requirements.txt     # Python backend dependencies
└── frontend/
    ├── src/
    │   ├── App.jsx          # Mission state, Monaco editor, & bounty UI
    │   ├── index.css        # Dark-mode cyberpunk aesthetics
    │   └── main.jsx         # React DOM mount point
    ├── package.json         # React & Monaco dependencies
    └── vite.config.js       # Vite build configuration
```

---

## 🚀 How to Run

### 1. Start FastAPI Backend:
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### 2. Start React Frontend:
```bash
cd frontend
npm install
npm run dev
```
*Open `http://localhost:5173` in your browser.*

---

## ⚖️ Intellectual Property & License

**Copyright (c) 2026 Kartik. All Rights Reserved.**

This repository and its source code are published for **viewing, evaluation, and portfolio demonstration purposes only**. No permission is granted to reproduce, distribute, modify, deploy, or commercially exploit this software. See the [LICENSE](LICENSE) file for complete legal terms.
