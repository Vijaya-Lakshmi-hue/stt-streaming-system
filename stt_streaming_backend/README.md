# 🎙️ Real-Time Speech-to-Text Streaming System

A real-time Speech-to-Text (STT) streaming backend built using **FastAPI**, **WebSockets**, **Faster-Whisper (Base Model)**, and **FFmpeg**.

This project captures live microphone audio from a browser, streams it to the backend in real time, processes it using AI, and returns live transcriptions instantly.

It is designed as a beginner-friendly internship project demonstrating real-time audio streaming, backend processing, and AI-based speech recognition.

---

# 📁 Project Structure

```
stt_streaming_backend/
│
├── app/
│   ├── ai/
│   │   └── whisper_engine.py
│   │
│   ├── handlers/
│   │   ├── stream_handler.py
│   │   └── websocket_handler.py
│   │
│   └── main.py
│
├── templates/
│   └── index.html
│
├── audio_chunks/
│
├── requirements.txt
│
└── run.py
```

---

# 🚀 Features

* 🎤 Live microphone audio capture from browser
* ⚡ Real-time WebSocket streaming
* 🤖 AI speech-to-text using Faster-Whisper (Base model)
* 🔄 Continuous streaming transcription (live updates)
* 🎧 VAD (Voice Activity Detection) filtering for better accuracy
* 🧹 Automatic audio file cleanup after session
* 📡 FastAPI backend
* 🖥️ Simple frontend interface

---

# ⚙️ Technologies Used

* Python
* FastAPI
* WebSockets
* Faster-Whisper
* FFmpeg
* HTML, CSS, JavaScript

---

# 🔧 Installation

## 1. Clone the Repository

```bash
git clone <your-repo-link>
cd stt_streaming_backend
```

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install FFmpeg

Download FFmpeg:
[https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)

Add it to system PATH and verify:

```bash
ffmpeg -version
```

---

# ▶️ Run the Project

```bash
python run.py
```

Open in browser:

```
http://localhost:8000
```

---

# 🧪 How It Works

## 1. Audio Capture (Frontend)

Browser records microphone audio using MediaRecorder:

```javascript
mediaRecorder.start(5000);
```

---

## 2. WebSocket Streaming

Audio chunks are sent as binary data:

```javascript
socket.send(event.data);
```

---

## 3. Backend Processing

FastAPI backend:

* Receives audio chunks
* Appends them into a continuous `.webm` stream file
* Converts WebM → WAV using FFmpeg

---

## 4. AI Transcription (Faster-Whisper Base Model)

```python
segments, info = model.transcribe(
    file_path,
    beam_size=5,
    vad_filter=True
)
```

* Beam search improves accuracy
* VAD removes silence for cleaner results

---

## 5. Response to Frontend

Backend sends live JSON response:

```json
{
  "chunk_id": 1,
  "text": "Hello, this is a streaming transcription test"
}
```

---

# 🤖 Model Configuration

```python
WhisperModel(
    "base",
    compute_type="int8",
    download_root="./models"
)
```

### Why this setup?

* Balanced accuracy + speed
* Suitable for real-time streaming
* Low memory usage
* Works well on CPU systems

---

# 📌 Future Improvements

* Multi-language transcription support
* Speaker diarization (who is speaking)
* Timestamp-based transcripts
* Save full session history
* Export transcript (TXT / PDF)
* Docker deployment
* Cloud deployment (AWS / Render / Azure)

---

# 📷 Sample Output

```
INFO: Transcript generated:
Hello, this is a streaming transcription test.
```

---

# 📚 Learning Outcomes

* Real-time WebSocket communication
* Audio streaming architecture
* FFmpeg audio processing
* AI speech recognition using Whisper
* Async backend development with FastAPI

---

# 👨‍💻 Author

Satish Yadav & Mandadapu Vijaya Lakshmi

