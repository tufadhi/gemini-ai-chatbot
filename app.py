from flask import Flask, request, jsonify, render_template_string
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
chat = client.chats.create(model="gemini-2.5-flash")

HTML = """
<!DOCTYPE html>
<html>
<head><title>Gemini Chatbot</title>
<style>
  body { font-family: Arial; max-width: 700px; margin: 40px auto; padding: 20px; background: #f4f4f4; }
  h2   { color: #0078d4; }
  #box { height: 400px; overflow-y: auto; border: 1px solid #ccc; padding: 15px;
         border-radius: 8px; margin-bottom: 10px; background: white; }
  .user { color: #0078d4; margin: 8px 0; }
  .bot  { color: #107c10; margin: 8px 0; }
  input { width: 78%; padding: 10px; border-radius: 6px; border: 1px solid #ccc; }
  button { padding: 10px 20px; background: #0078d4; color: white;
           border: none; border-radius: 6px; cursor: pointer; }
</style></head>
<body>
  <h2>🤖 Gemini AI Chatbot</h2>
  <div id="box"></div>
  <input id="inp" type="text" placeholder="Type your message..."
         onkeydown="if(event.key==='Enter') send()" />
  <button onclick="send()">Send</button>
<script>
  async function send() {
    const inp = document.getElementById('inp');
    const box = document.getElementById('box');
    const msg = inp.value.trim();
    if (!msg) return;
    box.innerHTML += `<p class="user"><b>You:</b> ${msg}</p>`;
    inp.value = '';
    box.innerHTML += `<p class="bot"><b>Bot:</b> Thinking...</p>`;
    const res = await fetch('/chat', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({message: msg})
    });
    const data = await res.json();
    const paras = box.querySelectorAll('p.bot');
    paras[paras.length - 1].innerHTML = `<b>Bot:</b> ${data.reply}`;
    box.scrollTop = box.scrollHeight;
  }
</script>
</body></html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat_endpoint():
    user_msg = request.json.get("message")
    response = chat.send_message(user_msg)
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(debug=True)