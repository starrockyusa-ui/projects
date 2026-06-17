from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class JiraIssue:
    key: str
    summary: str
    issue_type: str
    status: str
    labels: List[str] = field(default_factory=list)
    description: Optional[str] = None
    comments: List[Dict[str, str]] = field(default_factory=list)
    links: List[Dict[str, str]] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    fields: Dict[str, str] = field(default_factory=dict)

@dataclass
class StoryNode:
    key: str
    title: str
    node_type: str
    status: str
    labels: List[str] = field(default_factory=list)
    dependencies: List[str] = field(default_factory=list)
    dependents: List[str] = field(default_factory=list)
    ready: bool = False
    blocked_reasons: List[str] = field(default_factory=list)
    metadata: Dict[str, str] = field(default_factory=dict)

@dataclass
class ExecutionResult:
    story_key: str
    executed: bool
    skipped: bool
    reason: Optional[str] = None
    pr_url: Optional[str] = None
    jira_update: Optional[str] = None

@dataclass
class AWSResourcePlan:
    resource_id: str
    resource_type: str
    logical_name: str
    shared: bool = False
    reuse_recommended: bool = False
    notes: Optional[str] = None
