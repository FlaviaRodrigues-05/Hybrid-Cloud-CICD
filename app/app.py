from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

# -----------------------------
# Jenkins Configuration
# -----------------------------
JENKINS_URL = "http://localhost:8080"
JOB_NAME = "Hybrid-Cloud-CICD"

JENKINS_USER = "flaviarodrigues05"

# Don't hardcode your token.
# Set it as an environment variable.
JENKINS_TOKEN = os.getenv("JENKINS_API_TOKEN")


@app.route("/", methods=["GET", "POST"])
def home():

    deployment_status = ""
    deployment_url = ""

    if request.method == "POST":

        repo = request.form.get("repo")
        deployment = request.form.get("deployment")

        try:

            session = requests.Session()

            session.auth = (
                JENKINS_USER,
                JENKINS_TOKEN
            )

            # -----------------------------
            # Get Jenkins Crumb
            # -----------------------------
            crumb_response = session.get(
                f"{JENKINS_URL}/crumbIssuer/api/json"
            )

            if crumb_response.status_code != 200:
                deployment_status = (
                    f"Failed to get Jenkins crumb.<br>"
                    f"Status: {crumb_response.status_code}<br>"
                    f"{crumb_response.text}"
                )

                return render_template(
                    "index.html",
                    deployment_status=deployment_status,
                    deployment_url=""
                )

            crumb = crumb_response.json()

            headers = {
                crumb["crumbRequestField"]: crumb["crumb"]
            }

            # -----------------------------
            # Trigger Build
            # -----------------------------
            build = session.post(
                f"{JENKINS_URL}/job/{JOB_NAME}/buildWithParameters",
                headers=headers,
                params={
                    "REPO_URL": repo,
                    "DEPLOYMENT_TYPE": deployment
                }
            )

            if build.status_code in [200, 201, 202]:

                deployment_status = (
                    "✅ Jenkins build triggered successfully!"
                )

                if deployment == "private":
                    deployment_url = "http://localhost:5000"
                else:
                    deployment_url = "http://13.204.83.152:30080"

            else:

                deployment_status = (
                    f"Build failed.<br>"
                    f"Status: {build.status_code}<br>"
                    f"{build.text}"
                )

        except Exception as e:

            deployment_status = str(e)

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
    app.run(host="0.0.0.0", port=5000, debug=True)