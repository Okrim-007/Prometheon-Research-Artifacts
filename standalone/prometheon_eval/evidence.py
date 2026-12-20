"""Read access to the archived runs. Nothing is ever written below the evidence root.

Layout: <root>/<label>/rep<NN>/<TEST-n>/{result.json, artifacts/, generated_app/}, plus per label
functional.json and security_functional.json.

An optional overlay tree with the same layout holds publication derivatives (redacted copies). A file
present in the overlay takes precedence. In the public repository the two trees are already merged.
"""
from __future__ import annotations

import json
from pathlib import Path


class Evidence:
    def __init__(self, root: str | Path, overlay: str | Path | None = None):
        self.root = Path(root)
        self.overlay = Path(overlay) if overlay else None
        if not self.root.is_dir():
            raise SystemExit(f"evidence root not found: {self.root}")

    def file(self, path: Path) -> Path:
        """The readable file for a path below the root: its derivative if there is one."""
        if self.overlay:
            derived = self.overlay / path.relative_to(self.root)
            if derived.is_file():
                return derived
        return path

    def text(self, path: Path) -> str:
        return self.file(path).read_text(encoding="utf-8")

    def json(self, path: Path, default=None):
        path = self.file(path)
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default

    def run_dirs(self, label: str) -> list[Path]:
        """Directories of the completed runs of a label (those with a result.json)."""
        return [p.parent for p in sorted((self.root / label).glob("rep*/TEST-*/result.json"))]

    def oracle_rows(self, label: str) -> dict[tuple[int, str], dict]:
        """Recorded oracle observations per (repetition, test)."""
        rows = {}
        for name in ("security_functional.json", "functional.json"):  # the two domains are disjoint
            for r in self.json(self.root / label / name, []):
                rows[(r["rep"], r["test_id"])] = r
        return rows

    def fragment(self, run_dir: Path) -> dict | None:
        """The delivered code fragment of a pipeline run, None for a baseline or an early termination."""
        return self.json(run_dir / "artifacts" / "runtime" / "code_fragment.json")
