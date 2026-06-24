from __future__ import annotations


ALLOWED_PRIORITIES = {"low", "medium", "high"}
MAX_TITLE_LENGTH = 200


class InvalidTaskError(ValueError):
    """Raised when a task record is missing required fields."""


def parse_task(record: dict) -> dict:
    """Normalize a raw task record; raise InvalidTaskError on bad input."""
    title = record.get("title", "").strip()
    if not title:
        raise InvalidTaskError("Tasks must have a title")
    if len(title) > MAX_TITLE_LENGTH:
        raise InvalidTaskError(f"Title of length {len(title)} cannot be more than {MAX_TITLE_LENGTH} characters")
    prio = record.get("priority", "medium").strip().lower()
    if prio not in ALLOWED_PRIORITIES:
        prio = "medium"
    return {"title": title, "priority": prio, "done": False}

def priority_score(priority: str) -> int:
    """Return a numeric weight for sorting tasks by priority."""
    weights = {"low": 1, "medium": 2, "high": 3}
    return weights.get(priority, 0)

def sort_tasks(tasks):
    """Return tasks ordered by priority, highest first."""
    return sorted(tasks, key=lambda t: priority_score(t["priority"]), reverse=True)

def high_priority_titles(tasks: list[dict]) -> list[str]:
    return [t["title"] for t in tasks if t["priority"] == "high"]

def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

class Task:
    def __init__(self, title: str, priority: str = "medium"):
        self.title = title
        self.priority = priority
        self.done = False
    
    def complete(self):
        self.done = True
    
    def __repr__(self) -> str:
        return f"Task(title={self.title!r}, priority={self.priority!r}, done={self.done})"
    
    @classmethod
    def from_dict(cls, record: dict) -> "Task":
        """Build a Task from a raw record, validated through parse_task."""
        data = parse_task(record)
        return cls(title=data["title"], priority=data["priority"])
    
if __name__ == "__main__":
    raw = [
        {"title": "  Deploy ", "priority": "HIGH"},
        {"title": "Docs", "priority": "low"},
        {"title": "Hotfix", "priority": "high"},
        {"title": "HotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfixHotfix", "priority": "high"},
    ]
    parsed = [parse_task(r) for r in raw]
    print("parsed:", parsed)
    print("sorted:", sort_tasks(parsed))
    print("high priority:", high_priority_titles(parsed))

    task = Task("Ship release", "high")
    print(task)
    task.complete()
    print(task)

    task = Task.from_dict({"title": "   Eat ", "priority:": "-"})
    print(task)
    task.complete()
    print(task)