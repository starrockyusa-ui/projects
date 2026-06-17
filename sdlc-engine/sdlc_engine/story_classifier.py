from typing import Dict
from .models import StoryNode

class StoryClassifier:
    def classify_story(self, node: StoryNode) -> str:
        labels = [label.upper() for label in node.labels]
        title = node.title.upper()

        if "INFRA" in labels or "PLATFORM" in labels or "AWS" in title:
            return "INFRA"
        if "DATA" in labels or "DB" in title or "SCHEMA" in title:
            return "DATA"
        if "UI" in labels or "FRONTEND" in labels or "UX" in title:
            return "UI"
        if "TEST" in labels or "QA" in labels:
            return "TEST"
        if "SEC" in labels or "SECURITY" in title:
            return "SEC"
        if "API" in labels or "SERVICE" in labels or "BACKEND" in title:
            return "API"
        if node.node_type == "RELEASE":
            return "RELEASE"
        return "DOMAIN"

    def should_create_pr(self, classification: str) -> bool:
        return classification not in {"TEST", "RELEASE"}
