import csv
from pathlib import Path
from typing import List, Dict


class TextStorage:
    """
    Very simple CSV-backed storage for password entries.
    Columns: site, username, password
    """

    def __init__(self, file_path: str = "data/passwords.txt") -> None:
        self.path = Path(file_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            # initialize with header row
            self.path.write_text("site,username,password\n", encoding="utf-8")

    def list_entries(self) -> List[Dict[str, str]]:
        if not self.path.exists():
            return []
        text = self.path.read_text(encoding="utf-8").splitlines()
        if not text:
            return []
        header = [h.strip() for h in text[0].split(",")]
        rows = []
        for line in text[1:]:
            if not line.strip():
                continue
            parts = line.split(",")
            # pad/truncate to header length
            parts = (parts + [""] * len(header))[: len(header)]
            rows.append({header[i]: parts[i] for i in range(len(header))})
        return rows

    def add_entry(self, site: str, username: str, password: str) -> None:
        # naive CSV write (no escaping) — acceptable for prototype
        with self.path.open("a", encoding="utf-8", newline="") as f:
            f.write(f"{site},{username},{password}\n")

    def update_entry(self, index: int, site: str, username: str, password: str) -> None:
        """Update an entry at the given index (0-based, excluding header)."""
        entries = self.list_entries()
        if 0 <= index < len(entries):
            entries[index] = {"site": site, "username": username, "password": password}
            self._write_all_entries(entries)

    def delete_entry(self, index: int) -> None:
        """Delete an entry at the given index (0-based, excluding header)."""
        entries = self.list_entries()
        if 0 <= index < len(entries):
            entries.pop(index)
            self._write_all_entries(entries)

    def _write_all_entries(self, entries: List[Dict[str, str]]) -> None:
        """Rewrite the entire file with the given entries."""
        with self.path.open("w", encoding="utf-8", newline="") as f:
            f.write("site,username,password\n")
            for entry in entries:
                f.write(f"{entry['site']},{entry['username']},{entry['password']}\n")
