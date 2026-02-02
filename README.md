# 🧠 Smart Purchase Advisor (Local LLM Powered)

A command-line decision support system that helps users decide whether to **BUY**, **WAIT**, or **SKIP** a purchase using structured reasoning powered by a **local Large Language Model (LLM)** via **Ollama**.

This project runs fully **offline**, requires **no API keys**, has **no rate limits**, and avoids all paid APIs.

---

## ✨ Key Features

- 🧠 Local LLM reasoning using Ollama  
- ⚡ Single-pass analysis (no chained LLM calls)  
- 📊 Transparent scoring logic (0–100)  
- 💬 Clear, human-like advice (not robotic, not preachy)  
- 📴 Fully offline once the model is pulled  
- 🖥️ Clean CLI interface using `Typer` and `Rich`  

---

## 🏗️ How It Works (High-Level)

1. User inputs:
   - Product name
   - Price
   - Reason for purchase
2. A local LLM analyzes:
   - Motivation (rational vs emotional)
   - Urgency
   - Expected usage
   - Timing considerations
3. Deterministic logic computes a score
4. Final output:
   - **BUY / WAIT / SKIP**
   - Score (0–100)
   - Short, human-readable advice

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Ollama** (local LLM runtime)
- **Qwen 2.5 – 3B Instruct**
- `requests`
- `typer`
- `rich`

---

## 📁 Project Structure

project-root/
│
├── src/
│ ├── init.py
│ ├── main.py # CLI entry point
│ ├── llm.py # Ollama LLM interface
│ ├── logic.py # Decision & scoring logic
│ ├── utils.py # Text & price normalization
│ └── config.py # Ollama configuration


---

## ⚙️ Setup Instructions

### 1️⃣ Install Ollama
Download and install Ollama from:
https://ollama.com


Verify installation:
```bash
ollama --version
2️⃣ Pull the required model
ollama pull qwen2.5:3b-instruct
3️⃣ Install Python dependencies
pip install requests typer rich
▶️ Running the Application
From the project root directory:

python -m src.main
You will be prompted for:

📦 Product name

💰 Price

🤔 Reason for purchase

🧪 Sample Input
Product

noise cancelling headphones
Price

₹12000
Reason

my neighbors are loud and i need to focus on coding.
Sample Output

BUY
Score: 85/100
<clear, practical advice>
🎯 Why This Project?
Demonstrates practical LLM integration

Combines LLM reasoning + deterministic logic

Avoids API instability and cost issues

Designed for real-world decision support

Resume- and portfolio-ready

🔮 Future Improvements
Web UI (FastAPI / Streamlit)

Model auto-switching

Usage history and analytics

Larger local models (Qwen 7B / LLaMA 8B)

Prompt fine-tuning

📜 License
MIT License

