from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ------------------------------
# HOME PAGE
# ------------------------------
@app.route("/")
def exam():
    return render_template("exam.html")


# ------------------------------
# SUBMIT EXAM
# ------------------------------
@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    print("Received data:", data)

    trust_score = 1.0
    total_focus = 0
    total_copy = 0
    total_answer_changes = 0

    for qid, q in data.items():
        total_focus += q.get("focus", 0)
        total_copy += q.get("copy_paste", 0)
        total_answer_changes += q.get("answer_changes", 0)

    # 🔻 Penalties
    if total_copy >= 1:
        trust_score -= 0.3
    if total_copy >= 3:
        trust_score -= 0.3

    if total_focus >= 3:
        trust_score -= 0.2

    if total_answer_changes >= 5:
        trust_score -= 0.2

    trust_score = max(0, round(trust_score, 2))

    if trust_score >= 0.8:
        status = "✅ Normal Behavior"
    elif trust_score >= 0.5:
        status = "⚠️ Medium Risk"
    else:
        status = "🚨 High Risk (Cheating Suspected)"

    return jsonify({
        "trust_score": trust_score,
        "status": status
    })


# ------------------------------
# RUN SERVER
# ------------------------------
if __name__ == "__main__":
    app.run(debug=True)
