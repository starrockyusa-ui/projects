from typing import Dict, List
from .models import StoryNode, AWSResourcePlan

class AWSRulesEngine:
    def __init__(self, config=None):
        self.config = config or {}
        self.shared_resources = self._load_shared_resources()

    def _load_shared_resources(self) -> List[str]:
        return [
            "vpc-default",
            "shared-rds-cluster",
            "shared-s3-buckets",
            "shared-iam-roles",
        ]

    def validate_story(self, story: StoryNode, classification: str) -> Dict:
        if classification == "INFRA" and "shared" in [label.lower() for label in story.labels]:
            return {"blocked": False, "reason": "shared platform resource story"}

        if classification in {"PLATFORM", "INFRA"} and any(x in story.title.upper() for x in ["CREATE", "PROVISION", "DEPLOY"]):
            resources = self._extract_planned_resources(story)
            duplicates = [resource for resource in resources if resource in self.shared_resources]
            if duplicates:
                return {"blocked": True, "reason": f"duplicate AWS resource definitions detected: {duplicates}"}

        return {"blocked": False}

    def _extract_planned_resources(self, story: StoryNode) -> List[str]:
        return [segment.strip().lower().replace(" ", "-") for segment in story.title.split(" ") if segment.lower() in {"vpc", "rds", "lambda", "s3", "ecs", "eks", "iam"}]

    def generate_diagram_output(self, graph: Dict[str, StoryNode]) -> Dict[str, str]:
        return {
            "drawio": "TODO: generate draw.io diagram XML",
            "diagram_py": "TODO: generate diagram.py mapping",
        }

    def plan_shared_resource_reuse(self, story: StoryNode) -> AWSResourcePlan:
        return AWSResourcePlan(
            resource_id=f"plan-{story.key.lower()}",
            resource_type=story.node_type,
            logical_name=f"shared-{story.key.lower()}",
            shared=True,
            reuse_recommended=True,
            notes="Use platform-level shared resources instead of story-scoped infra creation.",
        )
