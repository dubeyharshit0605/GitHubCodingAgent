import argparse

from agent.tools import git_diff, read_file, run_tests, search_files


def main():
    parser = argparse.ArgumentParser(description="GitHub Coding Agent - Day 1")
    parser.add_argument("--repo", required=True, help="Path to local repo")
    parser.add_argument("--issue", required=True, help="Issue description")
    parser.add_argument("--query", default="", help="Search query")

    args = parser.parse_args()
    query = args.query or args.issue.split()[0]

    print("\n=== Issue ===")
    print(args.issue)

    print("\n=== Matching Files ===")
    matches = search_files(args.repo, query)

    if not matches:
        print("No files found.")
    else:
        for file_path in matches:
            print(f"- {file_path}")

    if matches:
        print("\n=== First Matching File ===")
        first_file = matches[0]
        print(f"File: {first_file}\n")
        print(read_file(args.repo, first_file))

    print("\n=== Test Result ===")
    print(run_tests(args.repo))

    print("\n=== Git Diff ===")
    diff = git_diff(args.repo)
    print(diff if diff else "No changes yet.")


if __name__ == "__main__":
    main()