from .mcp_integration import JiraMCPIntegration
from .dependency_engine import DependencyGraphBuilder
from .execution_engine import ExecutionEngine
from .story_classifier import StoryClassifier
from .aws_standards import AWSRulesEngine
from .pr_jira_automation import PRJiraAutomation

class SDLCOrchestrator:
    def __init__(self, config=None):
        self.config = config or {}
        self.mcp = JiraMCPIntegration()
        self.graph_builder = DependencyGraphBuilder()
        self.execution_engine = ExecutionEngine()
        self.classifier = StoryClassifier()
        self.aws_rules = AWSRulesEngine()
        self.pr_jira = PRJiraAutomation()

    def execute_jira_story(self, story_key: str):
        story_context = self.mcp.fetch_story_context(story_key)
        epic_key = story_context.get("epic_key")

        epic = self.mcp.fetch_epic(epic_key)
        stories = self.mcp.fetch_stories(epic_key)
        links = self.mcp.fetch_links_for_epic(epic_key)
        dependencies = self.mcp.fetch_dependencies_for_epic(epic_key)

        graph = self.graph_builder.build_graph(epic, stories, links, dependencies)
        readiness = self.graph_builder.validate_readiness(graph)

        blocked = [node for node in graph.values() if not node.ready]
        if blocked:
            self.graph_builder.generate_prerequisite_tasks(graph, blocked)
            return {
                "status": "blocked",
                "blocked": [node.key for node in blocked],
                "reasons": {node.key: node.blocked_reasons for node in blocked},
            }

        ordered_stories = self.execution_engine.schedule(graph)
        results = []

        for node in ordered_stories:
            classification = self.classifier.classify_story(node)
            aws_validation = self.aws_rules.validate_story(node, classification)
            result = self.execution_engine.execute(node, classification, aws_validation)
            if result.pr_url:
                self.pr_jira.create_pull_request_for_story(node, classification, result.pr_url)
            self.pr_jira.update_jira_for_story(node, result)
            results.append(result)

        return {
            "status": "executed",
            "order": [node.key for node in ordered_stories],
            "results": results,
        }
