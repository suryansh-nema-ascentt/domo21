import requests
import base64


class GitHubClient:
    def __init__(self, token: str = None):
        self.session = requests.Session()
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"
        self.session.headers["Accept"] = "application/vnd.github+json"
        self.api_base = "https://api.github.com"

    def _get(self, url, **params):
        response = self.session.get(url, params=params)
        if response.status_code >= 300:
            raise Exception(f"GitHub API error {response.status_code}: {response.text}")
        return response.json()

    def get_ref_sha(self, owner, repo, ref="main"):
        ref_url = f"{self.api_base}/repos/{owner}/{repo}/git/refs/heads/{ref}"
        data = self._get(ref_url)
        return data["object"]["sha"]

    def get_tree(self, owner, repo, sha, recursive=True):
        url = f"{self.api_base}/repos/{owner}/{repo}/git/trees/{sha}"
        params = {"recursive": 1} if recursive else {}
        return self._get(url, **params)["tree"]

    def get_blob_content(self, owner, repo, sha):
        url = f"{self.api_base}/repos/{owner}/{repo}/git/blobs/{sha}"
        data = self._get(url)
        if data.get("encoding") == "base64":
            return base64.b64decode(data["content"]).decode("utf-8", errors="replace")
        return data.get("content", "")

    def get_file_content(self, owner, repo, path, ref="main"):
        url = f"{self.api_base}/repos/{owner}/{repo}/contents/{path}"
        data = self._get(url, ref=ref)
        if data.get("encoding") == "base64":
            return base64.b64decode(data["content"]).decode("utf-8", errors="replace")
        return data.get("content", "")
