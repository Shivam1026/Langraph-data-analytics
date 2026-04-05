import json
import requests

def test_health():
    response = requests.get("http://127.0.0.1:8000/health")
    print(f"Health Check: {response.json()}")

def test_generate():
    payload = {"prompt": "What is the capital of France?"}
    response = requests.post("http://127.0.0.1:8000/generate", json=payload)
    print(f"Generate Response: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    test_health()
    test_generate()
