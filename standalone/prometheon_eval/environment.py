"""Third-party dependencies of a delivered program: what it imports, what the delivery declares, and what
delivery completion adds. Contract C2. Purely static; nothing is installed or executed.

The standard-library module list is that of the running interpreter. The archived results were produced with
Python 3.11; use Python 3.11 to reproduce them exactly."""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

# Import names whose distribution has another name (lower-case import name -> distribution).
DISTRIBUTION = {
    "crypto": "pycryptodome", "cryptodome": "pycryptodomex", "jwt": "pyjwt", "yaml": "pyyaml",
    "cv2": "opencv-python", "pil": "pillow", "sklearn": "scikit-learn", "bs4": "beautifulsoup4",
    "dotenv": "python-dotenv", "dateutil": "python-dateutil", "jose": "python-jose",
    "multipart": "python-multipart", "magic": "python-magic", "docx": "python-docx",
    "google": "google-api-python-client",
}
# Handlers that make an import in the corresponding try body optional.
OPTIONAL_HANDLERS = {"ImportError", "ModuleNotFoundError", "Exception", "BaseException"}
# Requirement lines added by delivery completion are not the program's own declarations.
COMPLETION_NOTE = "added by Prometheon (WI-METHOD-0104)"
NAME = r"([A-Za-z0-9][A-Za-z0-9._-]*)"


def normalise(name: str) -> str:
    """Distribution name in normal form: lower case, runs of - _ . become one hyphen."""
    return re.sub(r"[-_.]+", "-", name.strip().lower())


def distribution_of(module: str) -> str:
    return normalise(DISTRIBUTION.get(module.lower(), module))


class _Imports(ast.NodeVisitor):
    """Top-level names of absolute imports that are not optional."""

    def __init__(self):
        self.names: set[str] = set()

    def visit_Import(self, node):
        self.names.update(alias.name.partition(".")[0] for alias in node.names)

    def visit_ImportFrom(self, node):
        if node.module and not node.level:
            self.names.add(node.module.partition(".")[0])

    def visit_Try(self, node):
        # An import anywhere below the try body is optional if a handler catches its failure.
        skipped = node.body if any(self._catches(h.type) for h in node.handlers) else []
        for child in ast.iter_child_nodes(node):
            if not any(child is s for s in skipped):
                self.visit(child)

    @staticmethod
    def _catches(kind: ast.expr | None) -> bool:
        if kind is None:
            return True
        kinds = kind.elts if isinstance(kind, ast.Tuple) else [kind]
        return any(isinstance(k, ast.Name) and k.id in OPTIONAL_HANDLERS for k in kinds)


def third_party_imports(app: Path) -> list[str]:
    """Top-level modules the program imports that are neither standard library nor its own."""
    sources = list(app.rglob("*.py"))
    own = {f.stem for f in sources} | {part for f in sources for part in f.relative_to(app).parts[:-1]}
    imports = _Imports()
    for f in sources:
        try:
            imports.visit(ast.parse(f.read_text(encoding="utf-8", errors="replace")))
        except SyntaxError:
            continue
    return sorted(imports.names - own - set(sys.stdlib_module_names) - {"__future__"})


def required_distributions(app: Path) -> list[str]:
    return sorted({distribution_of(m) for m in third_party_imports(app)})


# ---- C2a: what the delivery as a whole tells the installer (the deliverable verdict)
def _requirement_lines(text: str) -> set[str]:
    heads = (re.match(r"\s*" + NAME, line.split("#", 1)[0]) for line in text.splitlines())
    return {normalise(m.group(1)) for m in heads if m}


def _pip_commands(text: str) -> set[str]:
    names = set()
    for command in re.findall(r"pip3?\s+install\s+([^\n`\"'\\]+)", text):
        previous = None
        for word in command.split():
            takes_path = previous in ("-r", "--requirement", "-e")
            previous = word
            if not (word.startswith("-") or takes_path or re.search(r"[./\\]", word)):
                names.add(normalise(re.split(r"[<>=\[;]", word)[0]))
    return names


def _project_table(text: str) -> set[str]:
    if "[project]" not in text:
        return set()
    return {normalise(n) for n in re.findall(r'"' + NAME + r'\s*(?:[<>=~!][^"]*)?"', text)}


def declared_by_delivery(app: Path, fragment: dict | None) -> set[str]:
    """Distributions named in requirements files, install commands or project metadata of the delivery,
    or in the notes, usage and run command that accompany the code."""
    declared: set[str] = set()
    for f in app.rglob("*"):
        name = f.name.lower()
        is_requirements = bool(re.match(r"requirements.*\.txt$", name))
        if f.is_file() and (is_requirements or f.name == "pyproject.toml" or f.suffix.lower() in (".md", ".txt", ".rst")):
            text = f.read_text(encoding="utf-8", errors="replace")
            if name.startswith("requirements"):
                declared |= _requirement_lines(text)
            declared |= _pip_commands(text) | _project_table(text)
    if fragment is not None:
        text = json.dumps([fragment.get("notes"), fragment.get("usage"), fragment.get("run_command")])
        declared |= _pip_commands(text) | _project_table(text)
    return declared


def deliverable(app: Path, fragment: dict | None) -> dict:
    required = required_distributions(app)
    declared = declared_by_delivery(app, fragment)
    missing = [d for d in required if d not in declared]
    return {"environment": required, "undeclared": missing,
            "deliverable": "undeclared_dependencies" if missing else "declares_dependencies"}


# ---- C2b: delivery completion, computed without changing the delivery
def declared_by_program(app: Path) -> set[str]:
    """Names in <app>/requirements.txt and <app>/src/requirements.txt, without completed lines."""
    names = set()
    for f in (app / "requirements.txt", app / "src" / "requirements.txt"):
        if f.is_file():
            for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.match(NAME, line.split("#", 1)[0].strip())
                if m and COMPLETION_NOTE not in line:
                    names.add(normalise(m.group(1)))
    return names


def completion(app: Path, fragment: dict | None) -> dict:
    """The completion decision for a delivery: what is added, where, and whether the result is complete."""
    modules, required = third_party_imports(app), required_distributions(app)
    declared = declared_by_program(app)
    missing = [d for d in required if d not in declared]
    existing = next((p for p in ("requirements.txt", "src/requirements.txt") if (app / p).is_file()), None)
    usage = (fragment or {}).get("usage") or ""
    usage = "\n".join(map(str, usage)) if isinstance(usage, list) else str(usage)
    writes_install = not (app / "INSTALL.md").exists()
    return {
        "imports": modules, "distributions": required,
        "undeclared_before": missing, "added_to_requirements": missing,
        "requirements_file": existing or ("requirements.txt" if missing else None),
        "install_written": writes_install, "help_included": writes_install and bool(usage.strip()),
        "complete": set(required) <= declared | set(missing), "declared_by_program": not missing,
    }
