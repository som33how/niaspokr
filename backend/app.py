from flask import Flask, jsonify
import subprocess

app = Flask(__name__)

TEST_APP_PATH = "/test_app"  # путь к тестовому приложению (см. orchestrator)

@app.route("/start", methods=["POST"])
def start_app():
    try:
        subprocess.run(
            ["docker-compose", "up", "-d"],
            cwd=TEST_APP_PATH,
            check=True
        )
        return jsonify({"status": "started"})
    except subprocess.CalledProcessError:
        return jsonify({"status": "error"}), 500

@app.route("/stop", methods=["POST"])
def stop_app():
    try:
        subprocess.run(
            ["docker-compose", "down"],
            cwd=TEST_APP_PATH,
            check=True
        )
        return jsonify({"status": "stopped"})
    except subprocess.CalledProcessError:
        return jsonify({"status": "error"}), 500

@app.route("/status", methods=["GET"])
def status_app():
    try:
        result = subprocess.run(
            ["docker-compose", "ps"],
            cwd=TEST_APP_PATH,
            capture_output=True,
            text=True
        )
        return jsonify({"status": result.stdout})
    except subprocess.CalledProcessError:
        return jsonify({"status": "error"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
