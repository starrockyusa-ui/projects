import argparse
from .orchestrator.sdlf_orchestrator import SDLFOrchestrator


def main():
    parser = argparse.ArgumentParser(prog="execute-jira-story")
    parser.add_argument("--story-key", required=True, help="Jira story key to execute")
    parser.add_argument("--dry-run", action="store_true", help="Run without external side effects")
    args = parser.parse_args()

    orchestrator = SDLFOrchestrator()
    result = orchestrator.execute_jira_story(args.story_key, dry_run=args.dry_run)
    print(result)


if __name__ == "__main__":
    main()
