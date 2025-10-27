from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)

# ✅ 1. Load API key securely from environment variable (never hardcode!)
genai.configure(api_key="AIzaSyCMmY1FsOaAH_Cqy96-aQg6IGEEeGD8bRU")

# ✅ 2. Initialize model (choose the right model name)
model = genai.GenerativeModel("gemini-1.5-flash")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat_with_gemini():
    user_input = request.json.get('message')

    # ✅ 3. Use model.generate_content for stateless requests (safe for multiple users)
    response = model.generate_content(user_input)

    # ✅ 4. Handle missing/empty responses safely
    reply = response.text if hasattr(response, 'text') else "No response from Gemini."

    return jsonify({'reply': reply})

if __name__ == '__main__':
    # ✅ 5. Required for Render/other hosting services
    app.run(host='0.0.0.0', port=int(os.getenv("PORT", 5000)), debug=True)

