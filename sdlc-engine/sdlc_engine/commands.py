import argparse
import os
from .orchestrator import SDLCOrchestrator


def main():
    parser = argparse.ArgumentParser(description="SDLC Orchestration Engine CLI")
    parser.add_argument("command", choices=["execute-jira-story"], help="Command to run")
    parser.add_argument("story_key", help="Jira story key to execute")
    args = parser.parse_args()

    orchestrator = SDLCOrchestrator(config={
        "jira_base_url": os.getenv("JIRA_MCP_BASE_URL"),
        "jira_api_token": os.getenv("JIRA_API_TOKEN"),
        "github_token": os.getenv("GITHUB_API_TOKEN"),
        "github_repo": os.getenv("GITHUB_REPOSITORY"),
    })

    if args.command == "execute-jira-story":
        result = orchestrator.execute_jira_story(args.story_key)
        print(result)


if __name__ == "__main__":
    main()
