from flask import Flask, request, jsonify, render_template_string
import ollama

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>ChatGPT-style Offline AI</title>
<style>
    body { font-family: Arial, sans-serif; background-color: #343541; margin: 0; padding: 0; color: #fff;}
    .chat-container { max-width: 800px; margin: 50px auto; background: #444654; border-radius: 10px; padding: 20px; }
    .chat-box { height: 500px; overflow-y: auto; padding: 10px; border-radius: 5px; background-color: #202123; }
    .message { display: flex; margin: 10px 0; max-width: 70%; }
    .message.user { justify-content: flex-end; }
    .message.bot { justify-content: flex-start; }
    .bubble { padding: 10px 15px; border-radius: 15px; line-height: 1.4; }
    .user .bubble { background-color: #10a37f; color: white; border-bottom-right-radius: 0; }
    .bot .bubble { background-color: #444654; color: white; border-bottom-left-radius: 0; }
    .avatar { width: 30px; height: 30px; border-radius: 50%; margin-right: 10px; }
    .user .avatar { margin-left: 10px; margin-right: 0; }
    .input-container { display: flex; margin-top: 10px; }
    input { flex: 1; padding: 10px; border-radius: 5px; border: none; outline: none; }
    button { margin-left: 10px; padding: 10px 20px; border-radius: 5px; background-color: #10a37f; color: white; border: none; cursor: pointer; }
    button:hover { background-color: #0f8c6d; }
    #typing { font-style: italic; margin: 5px; }
</style>
</head>
<body>
<div class="chat-container">
    <h2>Offline AI Chatbot</h2>
    <div id="chat-box" class="chat-box"></div>
    <div id="typing"></div>
    <div class="input-container">
        <input type="text" id="user_input" placeholder="Type a message..." onkeydown="if(event.key==='Enter'){sendMessage()}">
        <button onclick="sendMessage()">Send</button>
        <button onclick="clearChat()">Clear</button>
    </div>
</div>

<script>
async function sendMessage() {
    const input = document.getElementById('user_input');
    const message = input.value.trim();
    if(!message) return;

    const chatBox = document.getElementById('chat-box');

    // User message
    const userDiv = document.createElement('div');
    userDiv.className = 'message user';
    userDiv.innerHTML = '<div class="bubble">' + message + '</div>';
    chatBox.appendChild(userDiv);

    input.value = '';
    chatBox.scrollTop = chatBox.scrollHeight;

    // Typing indicator
    const typing = document.getElementById('typing');
    typing.innerText = "Bot is typing...";

    // Send to server
    const response = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: message})
    });
    const data = await response.json();

    // Bot message
    const botDiv = document.createElement('div');
    botDiv.className = 'message bot';
    botDiv.innerHTML = '<div class="bubble">' + data.reply + '</div>';
    chatBox.appendChild(botDiv);

    typing.innerText = "";
    chatBox.scrollTop = chatBox.scrollHeight;
}

function clearChat() {
    document.getElementById('chat-box').innerHTML = "";
}
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    response = ollama.chat(
        model="mybot",
        messages=[{"role": "user", "content": data["message"]}]
    )
    return jsonify({"reply": response["message"]["content"]})

app.run(port=5000)
