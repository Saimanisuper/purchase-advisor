import time
import json
import requests
from collections import deque
from .config import OLLAMA_MODEL, OLLAMA_URL


# ---------------- Rate Limiter ----------------
class RateLimiter:
    def __init__(self, max_calls=60, period=60):
        self.max_calls = max_calls
        self.period = period
        self.timestamps = deque()

    def wait(self):
        while True:
            now = time.time()
            while self.timestamps and self.timestamps[0] <= now - self.period:
                self.timestamps.popleft()

            if len(self.timestamps) < self.max_calls:
                break

            time.sleep(0.5)

        self.timestamps.append(time.time())


limiter = RateLimiter()


# ---------------- Ollama LLM Call ----------------
def call_llm(messages, json_mode=True):
    limiter.wait()

    # Convert chat messages to a single prompt
    prompt = ""
    for msg in messages:
        role = msg["role"].upper()
        content = msg["content"]
        prompt += f"{role}: {content}\n"

    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": 512
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    data = response.json()
    text = data.get("response", "").strip()

    if not text:
        raise RuntimeError("Ollama returned empty response")

    if not json_mode:
        return text

    try:
        return json.loads(
            text.split("```json")[-1].split("```")[0].strip()
        )
    except Exception:
        raise RuntimeError(
            "Failed to parse JSON from Ollama output.\n\nRaw output:\n" + text
        )
