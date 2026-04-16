# ops-pilot-ai

AI-powered IT support automation agent built using Python, Flask, and Playwright.

> Demo project that simulates real-world IT support workflows by converting natural language requests into actions performed on a web-based admin panel through browser automation.

---

## 🚀 Features (MVP)

- Natural language request handling  
- User creation workflow  
- Password reset workflow  
- Multi-step conditional execution (check → create → reset)  
- Browser-based automation using Playwright  
- Human-like interaction with web UI  
- Mock IT admin panel for testing  

---

## 🏗️ Architecture

User Input (Natural Language)  
→ Intent Parsing  
→ Decision Logic  
→ Task Execution Engine  
→ Playwright Browser Automation  
→ Flask Admin Panel  

---

## 🧩 Workflow Coverage

- User Management  
  - Create User  
  - Check if User Exists  

- Credential Operations  
  - Reset Password  

- Multi-step Workflow  
  - Check → Create → Reset  

Example:  
Check if user exists, if not create them, then reset password  

---

## 📁 Folder Structure

ops-pilot-ai/  
├── app.py  
├── agent.py  
├── templates/  
│   ├── index.html  
│   ├── create_user.html  
│   ├── reset_password.html  
├── README.md  

---

## 🛠️ Tech Stack

- Python  
- Flask  
- Playwright  
- HTML/CSS  

---

## ⚙️ How It Works

1. User provides a natural language request  
2. Agent extracts intent and required data (email)  
3. Decision logic determines the workflow  
4. Playwright performs UI actions (click, fill, submit)  
5. Task completes end-to-end  

---

## 🧪 Example Requests

Create user with email john@test.com  
Reset password for john@test.com  
Check if user exists, if not create them, then reset password for test@test.com  

---

## 🚀 Setup & Run

Install dependencies:  
pip install flask playwright  
playwright install  

Run app:  
python app.py  

Open:  
http://127.0.0.1:5000  

---

## 💡 Design Decisions

- UI-level automation to simulate real user behavior  
- No backend API shortcuts  
- Playwright for reliable browser automation  
- Rule-based logic for fast MVP  

---

## 🚧 Future Improvements

- LLM-based intent understanding  
- Cloud deployment  
- SaaS integrations  
- Authentication  
