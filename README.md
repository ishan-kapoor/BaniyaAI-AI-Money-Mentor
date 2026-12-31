# 💰 Baniya.AI: AI Money Mentor

A Streamlit app that helps young earners in India understand their finances: savings, a money health score, goal feasibility and a plain-language explanation from an LLM.

**Live demo:** https://baniya.netlify.app/

> Educational tool only. Not investment or financial advice.

## Problem
Many young professionals keep money idle, fear investing because nothing is explained clearly, and have no quick way to check whether a goal is realistic.

## How it works
Five stages run in order and pass one data dictionary along:

| Stage | Role |
|---|---|
| Intake | Collects income, expenses, goal amount and time horizon |
| Profiling | Calculates savings, savings rate and a 0-100 money health score |
| Planning | Works out the monthly saving the goal needs and the emergency fund |
| Validation | Checks whether the goal is achievable and writes a status message |
| Explanation | Sends the computed numbers to Google Gemini for a short plain-language explanation |

Design choice: all numbers are computed in plain Python so they are predictable and testable. The LLM only explains the results. If the Gemini call fails, the app shows a clearly labelled general fallback message.

## Tech stack
Python, Streamlit, Google Gemini API (`google-genai`)

## Run locally
```
git clone https://github.com/ishan-kapoor/BaniyaAI-AI-Money-Mentor.git
cd BaniyaAI-AI-Money-Mentor
pip install -r requirements.txt
cp .env.example .env      # then put your own key inside
streamlit run app.py
```

`.env` needs:
```
GEMINI_API_KEY=your_key_here
```

## Example
Input: income ₹50,000, expenses ₹30,000, goal ₹1,00,000 in 10 months
Output: savings ₹20,000 (40% savings rate), goal achievable, health score shown out of 100, followed by an AI explanation.

## Status and roadmap
Version 1 is a prototype. Planned for version 2:
- Unit tests for the financial calculations
- A test set of sample profiles to evaluate the explanations
- A "Learn" tab that answers questions from public investor-education material, with source citations (RAG)
- Docker and automated tests on every push

## Author
Ishan Kapoor: [GitHub](https://github.com/ishan-kapoor) | [LinkedIn](https://linkedin.com/in/ishankpr)
