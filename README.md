# OldThom-Chatbot

OldThom is a modular, rule-based chatbot built in Python.  
It combines emotion detection, intent recognition, and a propositional logic truth table generator into a structured conversational system.

This project demonstrates clean modular design, rule-based NLP techniques, and logical reasoning without using external AI libraries.

---

## Features

• Emotion Detection System  
Detects emotional tone using keyword matching:
- Sad
- Happy
- Angry
- Scared
- Motivated  

• Intent Recognition Engine  
Understands conversational intents such as:
- Greeting
- Advice
- Identity
- Help
- Achievement
- Failure
- Motivation
- Curiosity
- Friendship  

• Logic Mode – Truth Table Generator  

Generate truth tables using:

logic: A and B

The system:
- Detects variables automatically  
- Generates all possible combinations  
- Evaluates the expression  
- Displays a formatted truth table  

Example Output:

A | B | Result  
F | F | F  
F | T | F  
T | F | F  
T | T | T  

---

## Technologies Used

- Python 3  
- Regular Expressions (re)  
- itertools  
- random  

No external AI frameworks are used.

---

## How to Run

1. Clone the repository:

git clone https://github.com/yourusername/OldThom-Chatbot.git  
cd OldThom-Chatbot  

2. Run the program:

python main.py  

---

## Future Improvements

- Replace eval() with secure expression parser  
- Add GUI version  
- Deploy web version  
- Add memory-based conversation  
- Improve NLP accuracy  

---

## Author

Koushik Araveti  
Engineering Student | Robotics & Systems Enthusiast
