import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("HF_API_KEY")
API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

def read_input():
    with open("input.txt", "r", encoding="utf-8") as f:
        return f.read()

def write_output(content):
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(content)

def summarize(text):
    prompt = f"""
Summarize the following text, extract 5 keywords, and list key points:

{text}
"""

    response = requests.post(API_URL, headers=headers, json={"inputs": prompt})
    
    result = response.json()

    try:
        summary = result[0]["summary_text"]
    except:
        summary = str(result)

    return f"""
TÓM TẮT:
{summary}

KEYWORDS:
(Tự suy luận từ nội dung)

Ý CHÍNH:
(Tự suy luận từ nội dung)
"""

if __name__ == "__main__":
    text = read_input()
    result = summarize(text)
    print(result)