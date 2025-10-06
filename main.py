import argparse
import os
from gh_reader.repo_reader import RepoReader
from gh_reader.pr_reader import PRReader


def main():
    parser = argparse.ArgumentParser(description="Read GitHub repository files.")
    parser.add_argument("--owner", required=True)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--token", default=os.getenv("GITHUB_TOKEN"))
    sub = parser.add_subparsers(dest="mode", required=True)

    # all files
    all_cmd = sub.add_parser("all", help="Read all files at a branch or commit")
    all_cmd.add_argument("--ref", default="main")
    all_cmd.add_argument("--print-paths-only", action="store_true")

    # PR files
    pr_cmd = sub.add_parser("pr", help="Read changed files in a PR")
    pr_cmd.add_argument("--number", type=int, required=True)
    pr_cmd.add_argument("--print-paths-only", action="store_true")

    args = parser.parse_args()

    if args.mode == "all":
        reader = RepoReader(args.owner, args.repo, args.token)
        data = reader.read_all_files(args.ref)
        for path, content in data.items():
            if args.print_paths_only:
                print(path)
            else:
                print(f"\n===== {path} =====\n{content}")

    elif args.mode == "pr":
        reader = PRReader(args.owner, args.repo, args.token)
        data = reader.read_changed_files(args.number)
        for path, info in data.items():
            if args.print_paths_only:
                print(path)
            else:
                print(f"\n===== {path} [{info['status']}] =====\n{info['content']}")


if __name__ == "__main__":
    main()
