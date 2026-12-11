from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hybrid Cloud CI/CD Project</h1>
    <h3>Flask Application Running Successfully</h3>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy",
        "server": "AWS EC2",
        "application": "Hybrid Cloud Project"
    })

@app.route("/deployment/<deploy_type>")
def deployment(deploy_type):
    return jsonify({
        "Selected Deployment": deploy_type
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)