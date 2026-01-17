import json
import hmac
import hashlib
import requests
import os
from datetime import datetime, timezone

def submit_application():
    url = "https://b12.io/apply/submission"
    secret = "hello-there-from-b12"
    
    # Correctly building links from GitHub default environment variables
    server_url = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
    repo = os.environ.get("GITHUB_REPOSITORY", "user/repo")
    run_id = os.environ.get("GITHUB_RUN_ID", "0")

    payload = {
        "timestamp": datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
        "name": "Panindra Kumar Gadila",
        "email": "panigadila@gmail.com",
        "resume_link": "https://linkedin.com/in/panindra97",
        "repository_link": f"{server_url}/{repo}",
        "action_run_link": f"{server_url}/{repo}/actions/runs/{run_id}"
    }

    # Canonicalize JSON (Strict formatting)
    body = json.dumps(payload, sort_keys=True, separators=(',', ':')).encode('utf-8')

    # HMAC-SHA256 signature
    signature = hmac.new(secret.encode('utf-8'), body, hashlib.sha256).hexdigest()
    headers = {
        "Content-Type": "application/json",
        "X-Signature-256": f"sha256={signature}"
    }

    response = requests.post(url, data=body, headers=headers)
    
    if response.status_code == 200:
        print(f"Success! Receipt: {response.json().get('receipt')}")
    else:
        print(f"Failed: {response.status_code} - {response.text}")

if __name__ == "__main__":
    submit_application()
