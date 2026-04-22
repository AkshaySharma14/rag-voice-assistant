# 🎙️ AI Voice Assistant (RAG Based)

An intelligent **AI-powered voice assistant** built using **Retrieval-Augmented Generation (RAG)** architecture.
This system can handle **real-time user queries via voice**, retrieve relevant context using **FAISS**, and generate natural responses using an **LLM (Ollama - Qwen)**.

---

## 🚀 Features

* 🎤 Voice-based interaction (Twilio integration)
* 🧠 RAG pipeline (context + LLM response)
* 🔎 FAISS semantic search for relevant data
* 🌐 Multi-domain support (tech help, support, orders, payments, etc.)
* 🗣️ Hinglish conversational responses (human-like interaction)
* ⚡ Optimized with LLM warmup to reduce latency
* 🔄 Continuous conversation loop with stop conditions

---

## 🏗️ Tech Stack

* **Python**
* **Flask**
* **FAISS**
* **Sentence Transformers**
* **Ollama (Qwen LLM)**
* **Twilio (Voice API)**
* **SQLite**

---

## ⚙️ How It Works

1. User speaks via phone call
2. Twilio sends speech input to Flask server
3. Query is processed using FAISS to fetch relevant context
4. LLM generates a response using retrieved data
5. Response is converted to voice and played back to user

---

## 📂 Project Structure

```
rag-voice-assistant/
│
├── app/
│   ├── voice_server.py      # Flask server for handling calls
│   ├── query_handler.py     # Query processing logic
│   ├── ai_engine.py         # LLM interaction
│
├── data/
│   ├── rag_data.py          # Knowledge base
│   ├── db_setup.py          # Database initialization
│   ├── knowledge.db         # SQLite database (ignored)
│
├── config.py                # Configuration settings
├── requirements.txt         # Dependencies
├── .gitignore               # Ignored files
```

---

## 🛠️ Setup Instructions

### 1️⃣ Clone Repository

```
git clone https://github.com/AkshaySharma14/rag-voice-assistant.git
cd rag-voice-assistant
```

---

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Setup Database

```
python data/db_setup.py
```

---

### 4️⃣ Start LLM (Ollama)

```
ollama run qwen2.5:1.5b
```

---

### 5️⃣ Run Server

```
python app/voice_server.py
```

---

### 6️⃣ Expose using Ngrok

```
ngrok http 5000
```

Use the generated URL in Twilio webhook:

```
https://your-ngrok-url/voice
```

---

## 📞 Usage

* Call using Twilio number
* Ask queries like:

  * "Password reset kaise kare?"
  * "App crash ho raha hai kya karu?"
  * "Order track kaise karu?"
* Say **"bye"** to end the call

---

## 🔐 Security

* Sensitive credentials are not stored in code
* `.env` and secret files are excluded via `.gitignore`
* Follows best practices for secure API handling

---

## 🚀 Future Improvements

* Streaming responses for faster interaction
* Multi-language support
* UI dashboard for monitoring
* Deployment on cloud

---

## 👨‍💻 Author

**Akshay Sharma**
GitHub: https://github.com/AkshaySharma14

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
