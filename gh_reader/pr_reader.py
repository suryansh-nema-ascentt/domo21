from gh_reader.github_client import GitHubClient


class PRReader:
    def __init__(self, owner: str, repo: str, token: str = None):
        self.client = GitHubClient(token)
        self.owner = owner
        self.repo = repo

    def list_changed_files(self, pr_number: int):
        url = f"{self.client.api_base}/repos/{self.owner}/{self.repo}/pulls/{pr_number}/files"
        files = []
        page = 1
        while True:
            data = self.client._get(url, page=page, per_page=100)
            if not data:
                break
            files.extend(data)
            if len(data) < 100:
                break
            page += 1
        return files

    def get_pr_refs(self, pr_number: int):
        url = f"{self.client.api_base}/repos/{self.owner}/{self.repo}/pulls/{pr_number}"
        data = self.client._get(url)
        return {"base": data["base"]["sha"], "head": data["head"]["sha"]}

    def read_changed_files(self, pr_number: int) -> dict:
        refs = self.get_pr_refs(pr_number)
        head = refs["head"]
        changed = self.list_changed_files(pr_number)

        results = {}
        for item in changed:
            path = item["filename"]
            status = item["status"]
            if status == "removed":
                results[path] = {"status": status, "content": "<<REMOVED>>"}
                continue

            try:
                content = self.client.get_file_content(self.owner, self.repo, path, ref=head)
                results[path] = {"status": status, "content": content}
            except Exception as e:
                results[path] = {"status": status, "content": f"<<ERROR: {e}>>"}

        return results
