from typing import Dict, List
from .models import StoryNode, ExecutionResult
from .dependency_engine import DependencyGraphBuilder

class ExecutionEngine:
    def __init__(self):
        self.graph_builder = DependencyGraphBuilder()

    def schedule(self, graph: Dict[str, StoryNode]) -> List[StoryNode]:
        ordered = self.graph_builder.toposort(graph)
        return self._prioritize_lanes(ordered)

    def _prioritize_lanes(self, nodes: List[StoryNode]) -> List[StoryNode]:
        priority = {"PLATFORM": 0, "INFRA": 0, "DATA": 1, "SERVICE": 2, "API": 2, "UI": 3, "TEST": 4, "RELEASE": 5, "DOMAIN": 3, "SEC": 1}
        return sorted(nodes, key=lambda node: (priority.get(node.node_type, 3), node.key))

    def execute(self, node: StoryNode, classification: str, aws_validation: Dict) -> ExecutionResult:
        if aws_validation.get("blocked"):
            return ExecutionResult(story_key=node.key, executed=False, skipped=True, reason=aws_validation.get("reason"))

        node.ready = True
        pr_url = self._generate_pr(node, classification)
        return ExecutionResult(
            story_key=node.key,
            executed=True,
            skipped=False,
            reason="executed successfully",
            pr_url=pr_url,
        )

    def _generate_pr(self, node: StoryNode, classification: str) -> str:
        branch = f"feature/{node.key.lower()}"
        title = f"Implement {node.key}: {node.title}"
        body = (
            f"This PR implements {node.key} as a {classification} story.\n\n"
            "Includes generated implementation, unit tests, and documentation updates.\n"
        )
        return f"https://github.com/placeholder/repo/pull/{node.key}"
