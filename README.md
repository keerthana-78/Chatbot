#  Offline AI Chatbot

> A privacy-focused AI chatbot that runs locally using **Ollama + Llama 3.2**, with both **web-based text chat** and **voice interaction**.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Flask-Web%20App-black?style=for-the-badge&logo=flask" />
  <img src="https://img.shields.io/badge/Ollama-Local%20AI-white?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Llama%203.2-AI-purple?style=for-the-badge" />
</p>

##  Overview

**Offline AI Chatbot** is a locally running conversational AI application built with Python. It uses **Ollama** to run the **Llama 3.2** language model directly on your computer.

The project provides two ways to interact with the AI:

*  **Web Chatbot** — Chat with the AI through a browser-based interface.
*  **Voice Chatbot** — Speak to the chatbot and receive spoken responses.

The project is designed to demonstrate how modern AI applications can be built using **local LLMs**, reducing dependence on cloud-based AI APIs.

---

##  Features

*  Local AI responses using **Llama 3.2**
*  Local AI processing through **Ollama**
*  Flask-based web chatbot
*  Voice input
*  Text-to-speech responses
*  Desktop voice chatbot interface
*  Real-time interaction with the local LLM
*  Clear chat functionality
*  Keyboard-based message input
*  Background processing for voice interactions

---

##  Tech Stack

| Technology            | Purpose                   |
| --------------------- | ------------------------- |
| **Python**            | Core programming language |
| **Flask**             | Web application backend   |
| **Ollama**            | Local LLM runtime         |
| **Llama 3.2**         | AI language model         |
| **HTML**              | Web structure             |
| **CSS**               | UI styling                |
| **JavaScript**        | Frontend interaction      |
| **Tkinter**           | Desktop voice interface   |
| **SpeechRecognition** | Voice-to-text             |
| **pyttsx3**           | Text-to-speech            |

---

##  Project Structure

```text
Offline-AI-Chatbot/
│
├── app.py                 # Flask web application
├── voice.py               # Voice chatbot
├── requirements.txt       # Python dependencies
│
├── templates/
│   └── index.html         # Chatbot web interface
│
└── static/
    ├── style.css          # Website styling
    └── script.js          # Chat functionality
```

---

##  How It Works

```text
                 User
                  │
          ┌───────┴────────┐
          │                │
       Text Input       Voice Input
          │                │
          ▼                ▼
       Flask App      Speech Recognition
          │                │
          └───────┬────────┘
                  ▼
               Ollama
                  │
                  ▼
             Llama 3.2
                  │
                  ▼
             AI Response
              │       │
              ▼       ▼
          Web Chat   Voice Output
```

The user's message is sent to the locally running **Llama 3.2 model through Ollama**, which generates the response and returns it to the application.

---
##  Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Install Ollama

Install Ollama on your computer and make sure it is running.

Then download the Llama 3.2 model:

```bash
ollama pull llama3.2
```

You can verify that the model is available with:

```bash
ollama list
```

---

##  Run the Web Chatbot

Start the Flask application:

```bash
python app.py
```

Then open the local address shown by Flask in your browser.

Example:

```text
http://127.0.0.1:5000
```

---

##  Run the Voice Chatbot

Run:

```bash
python voice.py
```

The desktop voice interface will start.

Speak into your microphone and the chatbot will process the request using the local Llama 3.2 model.

---

##  Privacy

One of the main goals of this project is **local AI processing**.

The language model runs through Ollama on your own computer, meaning your conversations do not need to be sent to a cloud-based LLM API for AI generation.

> **Note:** The current voice implementation uses `SpeechRecognition` with Google's recognition service for speech-to-text, so voice input may require an internet connection. The AI inference itself is performed locally through Ollama.

---

##  Why Local AI?

Traditional AI chatbots often depend on cloud APIs.

This project explores an alternative approach:

**Cloud AI**

```text
User → Internet → Cloud API → AI Model → Response
```

**Local AI**

```text
User → Local Application → Ollama → Llama 3.2 → Response
```

Local AI can provide better privacy, reduced API dependency, and the ability to experiment with AI models directly on personal hardware.

---

##  Future Improvements

*  Conversation history
*  Persistent chatbot memory
*  PDF/document question answering
*  RAG-based knowledge retrieval
*  Fully offline speech recognition
*  Multiple language support
*  Support for multiple Ollama models
*  Streaming responses
*  Improved chatbot UI
*  User profiles
*  Chat history management

---

##  Project Objective

The objective of this project is to build a practical **local generative AI application** and demonstrate how open-source LLMs can be integrated into web and desktop applications without depending entirely on commercial cloud AI services.

---

##  Learning Outcomes

Through this project, you can learn:

* How to run an LLM locally
* How to integrate Ollama with Python
* How to build a chatbot using Flask
* How frontend and backend communicate
* How to implement voice interaction
* How text-to-speech works
* How local AI applications can be structured

---

##  Author

**Adhith S**

AI/ML • Full-Stack • IoT • Innovation

---

##  Support

If you find this project useful, consider giving the repository a  on GitHub.

**Built with Python + Ollama + Llama 3.2 **
