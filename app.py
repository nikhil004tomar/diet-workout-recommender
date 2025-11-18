from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os, sqlite3, jwt, datetime, requests
from werkzeug.security import generate_password_hash, check_password_hash
from models import get_db
from calorie import calorie_predictor

load_dotenv()

app = Flask(__name__)
CORS(app)

JWT_SECRET = os.getenv("JWT_SECRET", "MY_SECRET_KEY")
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")


# ---------------- JWT HELPERS ----------------
def create_token(user_id):
    return jwt.encode({
        "user_id": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(days=7)
    }, JWT_SECRET, algorithm="HS256")


def verify_token(token):
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except:
        return None


# ---------------- AUTH ROUTES ----------------
@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = generate_password_hash(data.get("password"))

    db = get_db()
    try:
        db.execute("INSERT INTO users (name,email,password) VALUES (?,?,?)",
                   (name, email, password))
        db.commit()
        return jsonify({"message": "Signup successful"})
    except:
        return jsonify({"error": "Email already exists"}), 400


@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()

    if not user or not check_password_hash(user["password"], password):
        return jsonify({"error": "Invalid email or password"}), 400

    token = create_token(user["id"])
    return jsonify({"token": token})


# ---------------- GET PLAN ROUTE ----------------
@app.route("/api/getPlan", methods=["POST"])
def get_plan():
    # Authentication
    token = request.headers.get("Authorization")
    if not token:
        return jsonify({"error": "Unauthorized"}), 401

    if token.startswith("Bearer "):
        token = token[7:]

    if not verify_token(token):
        return jsonify({"error": "Unauthorized"}), 401

    data = request.json

    # Extract values
    try:
        age = int(data.get("age"))
        weight = float(data.get("weight"))
        height = float(data.get("height"))
        gender = data.get("gender", "male")
        goal = data.get("goal", "maintain")
    except:
        return jsonify({"error": "Invalid input"}), 400

    calories = calorie_predictor(age, weight, height, goal)

    prompt = f"""
Create a detailed 7-day diet & workout plan for:
Age: {age}, Weight: {weight}kg, Height: {height}cm, Gender: {gender}
Goal: {goal}

Include:
• Breakfast, lunch, dinner, snacks (with emojis)
• Workouts with sets/reps
• Daily calorie target: {calories}
• Alternatives for Indian foods
"""

    # -------- Stable + Free AI via OpenRouter --------
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": "meta-llama/llama-3.1-8b-instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 1200
    }

    try:
        r = requests.post(url, json=body, headers=headers, timeout=60)
        r.raise_for_status()

        ai_text = r.json()["choices"][0]["message"]["content"]

        return jsonify({
            "calories": calories,
            "plan": ai_text
        })

    except Exception as e:
        return jsonify({"error": f"AI request failed: {str(e)}"}), 500


# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(port=5000, debug=True)
