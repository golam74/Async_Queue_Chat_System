# 🚀 Async Queue Chat System

A production-inspired asynchronous AI chat system built with **Python**, **asyncio**, and **Ollama** using the **Producer–Consumer** pattern.

This project demonstrates how AI requests can be processed asynchronously through a queue, making it a strong foundation for scalable AI applications.

---

## ✨ Features

- ⚡ Asynchronous Queue using `asyncio.Queue`
- 📬 Producer–Consumer Architecture
- 🤖 Ollama LLM Integration
- 📝 Structured Logging
- 🆔 Unique Message ID
- 🕒 Timestamp for each request
- 📦 Queue Size Monitoring
- ⚠️ Exception Handling
- 🛑 Graceful Shutdown
- 🧩 Modular Project Structure

---

## 🏗️ Architecture

```
            User
              │
              ▼
         Producer
              │
              ▼
       asyncio.Queue
              │
              ▼
          Consumer
              │
              ▼
            Ollama
              │
              ▼
        AI Response
```

---

## 📂 Project Structure

```text
Async_Queue_Chat_System/
│
├── app/
│   ├── config.py
│   ├── consumer.py
│   ├── llm.py
│   ├── logger.py
│   ├── producer.py
│   └── queue_manager.py
│
├── main.py
├── requirements.txt
├── README.md
└── .env.example
```

---

## 🛠️ Technologies Used

- Python 3.11+
- asyncio
- Ollama
- python-dotenv
- Logging

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/golam74/Async_Queue_Chat_System.git
```

### Enter Project

```bash
cd Async_Queue_Chat_System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create `.env`

```env
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=gemma2:2b
```

---

## Start Ollama

```bash
ollama serve
```

Pull Model

```bash
ollama pull gemma2:2b
```

---

## Run

```bash
python main.py
```

---

## Example

```
You : What is Python?

Producer Added Message

Consumer Processing...

AI :
Python is a high-level programming language...
```

---

## Learning Outcomes

This project demonstrates:

- Async Programming
- Event Loop
- Producer–Consumer Pattern
- Queue Management
- Background Workers
- AI Integration
- Modular Python Design
- Logging Best Practices

---

## Future Improvements

- FastAPI Integration
- WebSocket Chat
- Redis Queue
- RabbitMQ Support
- Kafka Integration
- Multi Consumer Scaling
- Docker Deployment

---

## Author

**Golam Israil**

AI Engineer | Python Developer | AI Automation Enthusiast

GitHub

https://github.com/golam74

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.