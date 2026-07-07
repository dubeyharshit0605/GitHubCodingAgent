from pathlib import Path
import subprocess


BLOCKED_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", ".pytest_cache"}
BLOCKED_FILES = {".env"}


def resolve_safe_path(repo_path: str, file_path: str) -> Path:
    repo = Path(repo_path).resolve()
    target = (repo / file_path).resolve()

    if target != repo and repo not in target.parents:
        raise ValueError("Unsafe path: file is outside repo")

    if any(part in BLOCKED_DIRS for part in target.parts):
        raise ValueError("Blocked path: protected directory")

    if target.name in BLOCKED_FILES:
        raise ValueError("Blocked path: protected file")

    return target


def search_files(repo_path: str, query: str) -> list[str]:
    repo = Path(repo_path).resolve()
    matches = []

    for path in repo.rglob("*"):
        if not path.is_file():
            continue
        if any(part in BLOCKED_DIRS for part in path.parts):
            continue
        if path.name in BLOCKED_FILES:
            continue

        relative_path = path.relative_to(repo)

        if query.lower() in str(relative_path).lower():
            matches.append(str(relative_path))
            continue

        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        if query.lower() in content.lower():
            matches.append(str(relative_path))

    return matches


def read_file(repo_path: str, file_path: str) -> str:
    path = resolve_safe_path(repo_path, file_path)
    return path.read_text(encoding="utf-8")


def write_file(repo_path: str, file_path: str, content: str) -> str:
    path = resolve_safe_path(repo_path, file_path)
    path.write_text(content, encoding="utf-8")
    return f"Updated {file_path}"


def run_tests(repo_path: str, command: str = "pytest") -> str:
    result = subprocess.run(
        command,
        cwd=repo_path,
        shell=True,
        text=True,
        capture_output=True,
        timeout=30,
    )
    return (result.stdout + result.stderr).strip()


def git_diff(repo_path: str) -> str:
    result = subprocess.run(
        ["git", "diff"],
        cwd=repo_path,
        text=True,
        capture_output=True,
    )

    if result.returncode != 0:
        return "No git diff available yet."

    return result.stdout.strip()