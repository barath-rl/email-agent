from flask import Flask, render_template, request
from agent.email_agent import EmailAgent

app = Flask(__name__)
agent = EmailAgent()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/send", methods=["POST"])
def send():
    recipient = request.form["recipient"]
    message = request.form["message"]
    result = agent.run(recipient, message)
    return render_template("result.html", result=result)


@app.errorhandler(Exception)
def handle_unexpected_error(e):
    """Catch-all handler so the user always sees a friendly page, never a traceback."""
    result = {
        "subject": "N/A",
        "body": "N/A",
        "status": f"Error: An unexpected error occurred — {str(e)}"
    }
    return render_template("result.html", result=result), 500


if __name__ == "__main__":
    app.run(debug=True)