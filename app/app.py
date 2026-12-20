from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Change this to your EC2 private IP
JENKINS_URL = "http://EC2_PRIVATE_IP:8080"

JENKINS_JOB = "Hybrid-Cloud-CICD"


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        repo_url = request.form.get("repo_url")
        deployment_type = request.form.get("deployment_type")

        if not repo_url:
            message = "Please enter GitHub repository URL"

        else:
            try:

                url = (
                    f"{JENKINS_URL}/job/"
                    f"{JENKINS_JOB}/buildWithParameters"
                )

                params = {
                    "REPO_URL": repo_url,
                    "DEPLOYMENT_TYPE": deployment_type
                }

                response = requests.post(
                    url,
                    params=params,
                    timeout=10
                )


                if response.status_code in [200, 201, 202]:
                    message = "Deployment started successfully! Check Jenkins."

                else:
                    message = (
                        f"Jenkins error: {response.status_code}"
                    )


            except Exception as e:

                message = f"Failed to connect to Jenkins: {e}"


    return render_template(
        "index.html",
        message=message
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )