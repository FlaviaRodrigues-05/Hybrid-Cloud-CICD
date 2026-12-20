from flask import Flask, render_template, request
import requests

app = Flask(__name__)

JENKINS_URL = "http://13.204.83.152:8080"
JENKINS_JOB = "Hybrid-Cloud-CICD"

JENKINS_USER = "admin"
JENKINS_TOKEN = "11c75a9118fd2d5109ddf4164a9051b3b8"



@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        repo_url = request.form.get("repo_url")
        deployment_type = request.form.get("deployment_type")

        if not repo_url:
            return render_template(
                "index.html",
                message="Please enter a GitHub repository URL."
            )

        try:

            session = requests.Session()
            session.auth = (JENKINS_USER, JENKINS_TOKEN)

            # Get Jenkins crumb (works whether CSRF is enabled or not)
            crumb_url = f"{JENKINS_URL}/crumbIssuer/api/json"

            crumb_response = session.get(
                crumb_url,
                timeout=10
            )

            headers = {}

            if crumb_response.status_code == 200:
                crumb = crumb_response.json()

                headers[
                    crumb["crumbRequestField"]
                ] = crumb["crumb"]

            build_url = (
                f"{JENKINS_URL}/job/"
                f"{JENKINS_JOB}/buildWithParameters"
            )

            payload = {
                "REPO_URL": repo_url,
                "DEPLOYMENT_TYPE": deployment_type
            }

            print("Triggering Jenkins...")
            print(build_url)
            print(payload)

            response = session.post(
                build_url,
                data=payload,
                headers=headers,
                timeout=20
            )

            print("Status:", response.status_code)
            print(response.text)

            if response.status_code in [200, 201, 202]:
                message = "Deployment started successfully!"

            else:
                message = (
                    f"Jenkins returned "
                    f"{response.status_code}"
                )

        except Exception as e:

            import traceback
            traceback.print_exc()

            message = f"Error: {e}"

    return render_template(
        "index.html",
        message=message
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )