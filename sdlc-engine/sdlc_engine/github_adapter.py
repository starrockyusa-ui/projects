import os
from typing import Dict
import requests

class GitHubAdapter:
    def __init__(self, config=None):
        self.config = config or {}
        self.token = self.config.get("github_token") or os.getenv("GITHUB_API_TOKEN")
        self.repo = self.config.get("github_repo") or os.getenv("GITHUB_REPOSITORY")
        self.base_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
        }

    def _request(self, method: str, path: str, json=None):
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = requests.request(method, url, headers=self.headers, json=json)
        response.raise_for_status()
        return response.json()

    def create_pull_request(self, title: str, body: str, head_branch: str, base_branch: str = "main") -> Dict:
        if not self.repo:
            raise ValueError("GITHUB_REPOSITORY is required")
        payload = {"title": title, "head": head_branch, "base": base_branch, "body": body}
        return self._request("POST", f"repos/{self.repo}/pulls", json=payload)

    def create_branch(self, branch_name: str, source_sha: str):
        return self._request("POST", f"repos/{self.repo}/git/refs", json={"ref": f"refs/heads/{branch_name}", "sha": source_sha})

    def get_default_branch_sha(self) -> str:
        repo_data = self._request("GET", f"repos/{self.repo}")
        branch = repo_data.get("default_branch", "main")
        ref = self._request("GET", f"repos/{self.repo}/git/ref/heads/{branch}")
        return ref.get("object", {}).get("sha")
