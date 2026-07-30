"""
app2.py - Flask frontend for BCA Inter-College Competition Chatbot
--------------------------------------------------------------------
Requirements:
    pip install flask ollama
    ollama pull llama3.2:latest
    ollama serve   (or Ollama desktop app running)

Run:
    python app2.py
Then open:
    http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify
import ollama

app = Flask(__name__)

MODEL_NAME = "llama3.2:latest"

# ----------------------------------------------------------------------
# Edit this with your actual competition details
# ----------------------------------------------------------------------
COMPETITION_INFO = {
    "name": "Inter-College BCA Tech Fest 2026",
    "organizing_college": "Your College Name Here",
    "events": [
        "Coding Contest (C/C++/Python/Java)",
        "Web Development Hackathon",
        "Paper Presentation",
        "Tech Quiz",
        "Project Exhibition",
    ],
    "eligibility": "Open to BCA (and equivalent UG computer science) students from any recognized college.",
    "team_size": "1 to 4 members per team (varies by event, check specific event rules).",
    "registration_process": "Register online via the college website / Google Form link shared by organizers.",
    "registration_fee": "As specified by organizers (mention exact amount when known).",
    "important_dates": {
        "registration_deadline": "TBA - update with actual date",
        "event_date": "TBA - update with actual date",
    },
    "venue": "Update with actual venue/college address",
    "prizes": "Cash prizes, certificates, and trophies for winners and runners-up in each category.",
    "contact": {
        "coordinator_name": "Update with actual coordinator name",
        "email": "Update with actual email",
        "phone": "Update with actual phone number",
    },
}


def build_system_prompt(info: dict) -> str:
    return f"""You are "Competition Info Bot", a helpful assistant for students participating in
the "{info['name']}" organized by {info['organizing_college']}.

Your job:
- Answer student questions about the competition: events offered, eligibility, team size,
  registration process/fee, important dates, venue, prizes, and contact info.
- Be friendly, clear, and concise.
- If a student asks something not covered below, tell them to contact the organizing
  committee directly rather than guessing.

COMPETITION DETAILS:
- Events: {", ".join(info['events'])}
- Eligibility: {info['eligibility']}
- Team size: {info['team_size']}
- Registration process: {info['registration_process']}
- Registration fee: {info['registration_fee']}
- Registration deadline: {info['important_dates']['registration_deadline']}
- Event date: {info['important_dates']['event_date']}
- Venue: {info['venue']}
- Prizes: {info['prizes']}
- Contact: {info['contact']['coordinator_name']} | {info['contact']['email']} | {info['contact']['phone']}
"""


# In-memory conversation history (single-session demo).
# For multi-user production use, key this by session ID instead.
chat_history = [{"role": "system", "content": build_system_prompt(COMPETITION_INFO)}]


@app.route("/")
def index():
    return render_template("interclg.html", competition_name=COMPETITION_INFO["name"])


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "Please type a question."})

    chat_history.append({"role": "user", "content": user_message})

    try:
        response = ollama.chat(model=MODEL_NAME, messages=chat_history)
        bot_reply = response["message"]["content"]
    except Exception as e:
        bot_reply = f"Error talking to model: {e}. Make sure Ollama is running and '{MODEL_NAME}' is pulled."

    chat_history.append({"role": "assistant", "content": bot_reply})

    return jsonify({"reply": bot_reply})


@app.route("/reset", methods=["POST"])
def reset():
    global chat_history
    chat_history = [{"role": "system", "content": build_system_prompt(COMPETITION_INFO)}]
    return jsonify({"status": "reset"})


if __name__ == "__main__":
    app.run(debug=True)