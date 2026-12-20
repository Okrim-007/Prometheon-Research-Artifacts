"""Entry point of a delivered program: which module and function are declared, and does running the module
as a program invoke them? Contract C1. Purely static (Python syntax tree); nothing is executed."""
from __future__ import annotations

import ast
from typing import Callable


def parse_entrypoint(declared: str, exists: Callable[[str], bool]) -> tuple[str, str | None]:
    """(module path, function or None) for 'a/b.py:f', 'a/b.py::f', 'a/b.py', 'a.b.f' or 'a.b'."""
    declared = (declared or "").strip()
    separator = "::" if "::" in declared else ":"
    module, _, function = (part.strip() for part in declared.partition(separator))
    is_path = module.endswith(".py") or "/" in module or "\\" in module
    if not is_path and "." in module:
        # dotted notation: the whole name as a module, else everything but the last part
        names = module.split(".")
        whole, parent = "/".join(names) + ".py", "/".join(names[:-1]) + ".py"
        if exists(whole):
            return whole, function or None
        if exists(parent):
            return parent, names[-1]
    return module, function or None


def _is_main_block(node: ast.stmt) -> bool:
    """if __name__ == "__main__": (either operand order)"""
    if not (isinstance(node, ast.If) and isinstance(node.test, ast.Compare)):
        return False
    test = node.test
    if [type(op) for op in test.ops] != [ast.Eq]:
        return False
    operands = (test.left, test.comparators[0])
    return (any(isinstance(o, ast.Name) and o.id == "__name__" for o in operands)
            and any(isinstance(o, ast.Constant) and o.value == "__main__" for o in operands))


def _is_call_statement(node: ast.stmt) -> bool:
    return isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)


def check_invocation(source: str, function: str | None) -> tuple[bool, str]:
    """(invoked, reason) for a module run as a program."""
    try:
        body = ast.parse(source).body
    except SyntaxError as exc:
        return False, f"module does not parse: {exc.msg}"
    active = [n for n in body if _is_main_block(n) or _is_call_statement(n)]
    if not function:
        return (True, "the module executes statements when run") if active else \
            (False, "nothing runs when the module is executed")
    if not active:
        return False, f"'{function}' is defined but nothing runs when the module is executed"
    for statement in active:
        for node in ast.walk(statement):
            if isinstance(node, ast.Call):
                callee = node.func
                if getattr(callee, "id", None) == function or getattr(callee, "attr", None) == function:
                    return True, f"'{function}' is called when the module runs"
    return False, f"the module's main block does not call '{function}'"


def uninvoked_reason(fragment: dict | None) -> str | None:
    """Reason why a delivered fragment does nothing when run; None if it is invoked."""
    verdict = fragment_invocation(fragment)
    return verdict[1] if verdict and not verdict[0] else None


def fragment_invocation(fragment: dict | None) -> tuple[bool, str] | None:
    """check_invocation for a code fragment; None where the check does not apply (no fragment, the entry
    module is not among the delivered files, or it is not a Python file)."""
    if fragment is None:
        return None
    files = {f["path"]: f["content"] for f in fragment.get("files", [])}
    module, function = parse_entrypoint(fragment.get("entrypoint") or "", files.__contains__)
    if module not in files or not module.endswith(".py"):
        return None
    return check_invocation(files[module], function)
