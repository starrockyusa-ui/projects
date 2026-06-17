import os
from typing import Dict, List, Optional
import requests
from .models import JiraIssue


class JiraMCPIntegration:
    def __init__(self, config=None):
        self.config = config or {}
        self.base_url = self.config.get("jira_base_url") or os.getenv("JIRA_MCP_BASE_URL")
        self.auth_token = self.config.get("jira_api_token") or os.getenv("JIRA_API_TOKEN")
        self.headers = {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": "application/json",
        }

    def _request(self, path: str, params=None) -> Dict:
        url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        response = requests.get(url, headers=self.headers, params=params or {})
        response.raise_for_status()
        return response.json()

    def fetch_story_context(self, story_key: str) -> Dict[str, Optional[str]]:
        issue = self._request(f"issue/{story_key}")
        epic_key = None
        for field_key, field in issue.get("fields", {}).items():
            if isinstance(field, dict) and field.get("name") == "Epic Link":
                epic_key = field.get("value")
        return {
            "story_key": story_key,
            "epic_key": epic_key,
            "summary": issue.get("fields", {}).get("summary"),
            "status": issue.get("fields", {}).get("status", {}).get("name"),
        }

    def fetch_epic(self, epic_key: str) -> JiraIssue:
        raw = self._request(f"issue/{epic_key}")
        return self._build_issue(raw)

    def fetch_stories(self, epic_key: str) -> List[JiraIssue]:
        jql = f'"Epic Link" = {epic_key} ORDER BY created ASC'
        raw = self._request("search", params={"jql": jql, "maxResults": 100})
        return [self._build_issue(issue) for issue in raw.get("issues", [])]

    def fetch_links_for_epic(self, epic_key: str) -> List[Dict]:
        epic = self._request(f"issue/{epic_key}")
        links = []
        for issue_link in epic.get("fields", {}).get("issuelinks", []):
            source = epic_key
            target = None
            if issue_link.get("outwardIssue"):
                target = issue_link["outwardIssue"]["key"]
            elif issue_link.get("inwardIssue"):
                target = issue_link["inwardIssue"]["key"]
            if target:
                links.append({"source": source, "target": target})
        return links

    def fetch_dependencies_for_epic(self, epic_key: str) -> List[Dict]:
        stories = self.fetch_stories(epic_key)
        dependencies = []
        for story in stories:
            raw = self._request(f"issue/{story.key}")
            for issue_link in raw.get("fields", {}).get("issuelinks", []):
                if issue_link.get("type", {}).get("name") in {"Blocks", "Depends On", "Dependency"}:
                    if issue_link.get("outwardIssue"):
                        dependencies.append({"source": story.key, "target": issue_link["outwardIssue"]["key"]})
                    elif issue_link.get("inwardIssue"):
                        dependencies.append({"source": issue_link["inwardIssue"]["key"], "target": story.key})
        return dependencies

    def _build_issue(self, raw: Dict) -> JiraIssue:
        fields = raw.get("fields", {})
        return JiraIssue(
            key=raw.get("key"),
            summary=fields.get("summary", ""),
            issue_type=fields.get("issuetype", {}).get("name", "Story"),
            status=fields.get("status", {}).get("name", "Open"),
            labels=fields.get("labels", []),
            description=fields.get("description", ""),
            comments=[{"author": c.get("author", {}).get("displayName"), "body": c.get("body")} for c in fields.get("comment", {}).get("comments", [])],
            links=[],
            dependencies=[],
            fields={k: str(v) for k, v in fields.items() if k not in {"description", "labels", "comment", "issuelinks"}},
        )
