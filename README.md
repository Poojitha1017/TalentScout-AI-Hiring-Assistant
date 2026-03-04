# 🧠 TalentScout – AI-Powered Interview Assistant

## 📌 Overview

TalentScout is an AI-driven interview assistant designed to simulate structured technical interviews for software engineering roles.  

The system collects candidate information, validates inputs, performs logical consistency checks, and conducts a multi-stage interview process covering technical, project, system design, and behavioral aspects.

This project demonstrates structured conversational flow, validation handling, deterministic state transitions, and interview automation logic.

---

## 🚀 Features

### ✅ 1. Structured Candidate Information Collection

The system collects and validates:

- Full Name  
- Email Address  
- Phone Number  
- Current Location  
- Desired Position(s)  
- Years of Experience  
- Tech Stack  

Input validation ensures completeness, correctness, and formatting integrity.

---

### ✅ 2. Timeline Conflict Detection

The system detects logical inconsistencies such as:

- Claiming more years of experience than possible since graduation  
- Claiming significant experience while still studying  

If a conflict is detected, the interview terminates to maintain data integrity.

---

### ✅ 3. Multi-Stage Interview Flow

The interview follows a deterministic stage-based progression:

1. Greeting  
2. Information Collection  
3. Technical Interview (Maximum 3 questions)  
4. Project Discussion  
5. System Design Question  
6. Behavioral Question  
7. Closing  

Each stage transitions logically based on user responses and system rules.

---

### ✅ 4. Relevance Detection for Technical Answers

Technical responses are evaluated for relevance using keyword overlap logic.

- First irrelevant response → Warning issued  
- Second irrelevant response → Question skipped  

This prevents non-serious or unrelated answers from progressing the interview unfairly.

---

### ✅ 5. Controlled Question Limits

To maintain structure and realism:

- Maximum 3 technical questions  
- 1 project deep-dive question  
- 1 system design question  
- 1 behavioral question  

This ensures interview consistency and avoids infinite loops.

---

## 🏗️ System Architecture

The system follows a modular design:

- `handle_stage()` → Core interview flow controller  
- `validators.py` → Input validation logic  
- `interview_engine.py` → Question generation and response handling  
- `state_manager.py` → Session and candidate state management  

The application uses a state-driven architecture to maintain deterministic conversation flow.

---

## 🧩 Design Principles

- Deterministic stage-based flow  
- Strict input validation  
- Logical consistency enforcement  
- Controlled interview progression  
- Modular and extensible structure  

The system prioritizes structure and reliability over randomness.

---

## 🔮 Future Improvements

- Role-specific system design questions  
- Dynamic behavioral questions based on experience level  
- NLP-based semantic relevance detection  
- Scoring and performance evaluation metrics  
- Interview transcript export functionality  
- Role-based difficulty adaptation  

---

## ⚙️ How to Run

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the Application

```bash
streamlit run app.py
```

---

## 📎 Conclusion

TalentScout demonstrates how AI-driven conversational systems can simulate structured technical interviews while maintaining validation rigor, logical flow control, and realistic hiring workflow simulation.

The project showcases a practical implementation of conversational state management combined with validation and structured progression logic.

---

## 👨‍💻 Author

Developed as part of an AI Interview Assistant assignment demonstrating structured conversational system design and interview automation.