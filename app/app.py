from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    deployment_status = ""
    deployment_url = ""

    if request.method == "POST":

        repo = request.form.get("repo")
        deployment = request.form.get("deployment")

        if deployment == "private":

            deployment_status = "Deployment Successful (Private Server)"

            deployment_url = "http://localhost:5000"

        elif deployment == "public":

            deployment_status = "Deployment Successful (AWS EC2)"

            deployment_url = "http://YOUR-EC2-PUBLIC-IP:5000"

        else:

            deployment_status = "Please select a deployment type."

    return render_template(
        "index.html",
        deployment_status=deployment_status,
        deployment_url=deployment_url
    )


@app.route("/health")
def health():

    return {
        "status": "Running",
        "application": "Hybrid Cloud Deployment Portal"
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)