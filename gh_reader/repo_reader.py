from gh_reader.github_client import GitHubClient


class RepoReader:
    def __init__(self, owner: str, repo: str, token: str = None):
        self.client = GitHubClient(token)
        self.owner = owner
        self.repo = repo

    def read_all_files(self, ref="main") -> dict:
        sha = self.client.get_ref_sha(self.owner, self.repo, ref)
        tree = self.client.get_tree(self.owner, self.repo, sha)
        files = [t for t in tree if t["type"] == "blob"]

        results = {}
        for f in files:
            try:
                content = self.client.get_blob_content(self.owner, self.repo, f["sha"])
                results[f["path"]] = content
            except Exception as e:
                results[f["path"]] = f"<<ERROR: {e}>>"
        return results
