from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        deployment = request.form.get("deployment")

        if deployment == "private":
            message = "✅ Private Deployment Selected (AWS EC2)"
        elif deployment == "public":
            message = "✅ Public Deployment Selected (AWS Lambda)"

    return render_template("index.html", message=message)

@app.route("/health")
def health():
    return {
        "status": "Running",
        "application": "Hybrid Cloud CI/CD Project"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)