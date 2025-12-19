import subprocess
import sys

TEST_APP_PATH = "/test_app"  # путь к тестовому приложению (docker-compose)

def start_app():
    print("Starting test app...")
    subprocess.run(["docker-compose", "up", "-d"], cwd=TEST_APP_PATH, check=True)
    print("Test app started.")

def stop_app():
    print("Stopping test app...")
    subprocess.run(["docker-compose", "down"], cwd=TEST_APP_PATH, check=True)
    print("Test app stopped.")

def status_app():
    print("Checking status...")
    result = subprocess.run(
        ["docker-compose", "ps"],
        cwd=TEST_APP_PATH,
        capture_output=True,
        text=True
    )
    print(result.stdout)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python orchestrator.py [start|stop|status]")
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "start":
        start_app()
    elif command == "stop":
        stop_app()
    elif command == "status":
        status_app()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
