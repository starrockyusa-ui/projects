from typing import Dict, List
from .models import StoryNode, JiraIssue

class DependencyGraphBuilder:
    def build_graph(self, epic: JiraIssue, stories: List[JiraIssue], links: List[Dict], dependencies: List[Dict]) -> Dict[str, StoryNode]:
        graph = {}
        graph[epic.key] = StoryNode(
            key=epic.key,
            title=epic.summary,
            node_type="RELEASE",
            status=epic.status,
            labels=epic.labels,
        )

        for story in stories:
            node_type = self.classify_node_type(story)
            graph[story.key] = StoryNode(
                key=story.key,
                title=story.summary,
                node_type=node_type,
                status=story.status,
                labels=story.labels,
                dependencies=story.dependencies,
            )

        for link in links:
            source = link.get("source")
            target = link.get("target")
            if source in graph and target in graph:
                graph[source].dependents.append(target)
                graph[target].dependencies.append(source)

        for dep in dependencies:
            owner = dep.get("source")
            dependent = dep.get("target")
            if owner in graph and dependent in graph and owner not in graph[dependent].dependencies:
                graph[dependent].dependencies.append(owner)
                graph[owner].dependents.append(dependent)

        return graph

    def classify_node_type(self, story: JiraIssue) -> str:
        labels = [label.upper() for label in story.labels]
        summary = story.summary.upper()

        if "INFRA" in labels or "PLATFORM" in labels or "AWS" in summary:
            return "PLATFORM"
        if "DATA" in labels or "DB" in summary or "SCHEMA" in summary:
            return "DATA"
        if "UI" in labels or "FRONTEND" in summary or "UX" in summary:
            return "UI"
        if "TEST" in labels or "QA" in labels:
            return "TEST"
        if "RELEASE" in labels or story.issue_type.upper() == "EPIC":
            return "RELEASE"
        if "SEC" in labels or "SECURITY" in summary:
            return "SEC"
        if "API" in labels or "SERVICE" in labels or "BACKEND" in summary:
            return "SERVICE"
        return "DOMAIN"

    def validate_readiness(self, graph: Dict[str, StoryNode]) -> Dict[str, StoryNode]:
        for node in graph.values():
            if not node.dependencies:
                node.ready = True
                continue
            missing = [dep for dep in node.dependencies if dep not in graph or graph[dep].status.lower() not in {"done", "done"}]
            if missing:
                node.ready = False
                node.blocked_reasons.append(f"missing dependencies: {missing}")
            else:
                node.ready = True
        return graph

    def toposort(self, graph: Dict[str, StoryNode]) -> List[StoryNode]:
        in_degree = {key: len(node.dependencies) for key, node in graph.items()}
        ready = [key for key, degree in in_degree.items() if degree == 0]
        ordered = []

        while ready:
            current = ready.pop(0)
            ordered.append(graph[current])
            for child in graph[current].dependents:
                in_degree[child] -= 1
                if in_degree[child] == 0:
                    ready.append(child)

        if len(ordered) != len(graph):
            raise ValueError("Cyclic or incomplete dependency graph detected")

        return ordered

    def get_execution_lanes(self, graph: Dict[str, StoryNode]) -> Dict[str, List[StoryNode]]:
        lanes = {"UI": [], "API": [], "DATA": [], "INFRA": [], "TEST": [], "DOMAIN": [], "RELEASE": [], "SEC": []}
        for node in graph.values():
            lane = node.node_type if node.node_type in lanes else "DOMAIN"
            lanes[lane].append(node)
        return lanes

    def generate_prerequisite_tasks(self, graph: Dict[str, StoryNode], blocked_nodes: List[StoryNode]):
        for node in blocked_nodes:
            if not node.dependencies:
                continue
            missing = [dep for dep in node.dependencies if dep not in graph]
            if missing:
                node.blocked_reasons.append("prerequisite environment or dependency story missing")
