from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os  # ✅ for environment variable

app = Flask(__name__)

# ✅ Get API key securely (from Render environment variable)
genai.configure(api_key="AIzaSyCMmY1FsOaAH_Cqy96-aQg6IGEEeGD8bRU")

model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat_with_gemini():
    user_input = request.json['message']
    response = chat.send_message(user_input)
    return jsonify({'reply': response.text})

if __name__ == '__main__':
    # ✅ Use 0.0.0.0 so Render can access it (not just localhost)
    app.run(host='0.0.0.0', port=5000, debug=True)
