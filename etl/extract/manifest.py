from pathlib import Path
import yaml

class ChecksumManifest:
    def __init__(
        self,
        path: Path
    ):
        self.path = path
        self.data = self._load()

    def _load(self):
        with self.path.open() as file:
            return yaml.safe_load(file)

    def get_checksum(
        self,
        filename: str
    ):
        return (
            self.data
            .get("files", {})
            .get(filename, {})
            .get("sha256")
        )