import os
import requests
from .models import StoryNode, ExecutionResult

class JiraAdapter:
    def __init__(self, config=None):
        self.config = config or {}
        self.base_url = self.config.get("jira_base_url") or os.getenv("JIRA_MCP_BASE_URL")
        self.auth_token = self.config.get("jira_api_token") or os.getenv("JIRA_API_TOKEN")
        self.headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": "application/json",
        }

    def _request(self, method: str, path: str, json=None):
        url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        response = requests.request(method, url, headers=self.headers, json=json)
        response.raise_for_status()
        return response.json()

    def add_comment(self, issue_key: str, body: str):
        self._request("POST", f"issue/{issue_key}/comment", json={"body": body})

    def transition_issue(self, issue_key: str, transition_id: str):
        self._request("POST", f"issue/{issue_key}/transitions", json={"transition": {"id": transition_id}})

    def update_story_status(self, story_key: str, status: str):
        self.add_comment(story_key, f"SDLC Engine updated status to {status}.")

    def post_execution_summary(self, story: StoryNode, result: ExecutionResult):
        body = (
            f"SDLC Engine completed execution for {story.key}.\n\n"
            f"- Status: {result.reason}\n"
            f"- PR: {result.pr_url or 'none'}\n"
            f"- Blocked: {result.skipped}\n"
        )
        self.add_comment(story.key, body)
