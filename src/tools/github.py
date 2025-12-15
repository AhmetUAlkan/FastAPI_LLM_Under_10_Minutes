import os
import requests
import base64

class GitHubTools:
    """
    Tools for interacting with GitHub repositories via the GitHub API.
    """
    def __init__(self, repo_url: str):
        self.repo_url = repo_url
        self.api_base_url = self._get_api_url(repo_url)
        # Assuming GitHub Token might be in env for higher rate limits, but optional for public repos
        self.headers = {
            "Accept": "application/vnd.github.v3+json"
        }
        token = os.getenv("GITHUB_TOKEN")
        if token:
            self.headers["Authorization"] = f"token {token}"

    def _get_api_url(self, repo_url: str) -> str:
        """
        Converts a standard GitHub URL (https://github.com/user/repo)
        to the API URL (https://api.github.com/repos/user/repo).
        """
        if "github.com" not in repo_url:
            raise ValueError("Invalid GitHub URL")
        
        # Remove trailing slash
        repo_url = repo_url.rstrip("/")
        parts = repo_url.split("/")
        user = parts[-2]
        repo = parts[-1]
        return f"https://api.github.com/repos/{user}/{repo}"

    def list_files(self, path: str = "") -> str:
        """
        Lists files in the repository at the given path.
        """
        url = f"{self.api_base_url}/contents/{path}"
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            items = response.json()
            # Simple listing: type (file/dir) - name
            file_list = [f"{item['type']}: {item['path']}" for item in items]
            return "\n".join(file_list)
        else:
            return f"Error listing files: {response.status_code} - {response.text}"

    def read_file(self, file_path: str) -> str:
        """
        Reads the content of a specific file.
        """
        url = f"{self.api_base_url}/contents/{file_path}"
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            data = response.json()
            if "content" in data and data["encoding"] == "base64":
                content = base64.b64decode(data["content"]).decode("utf-8")
                return content
            else:
                return "File content not found or encoding not supported."
        else:
            return f"Error reading file: {response.status_code} - {response.text}"