#!/usr/bin/env python3
"""
Linter to enforce layer architecture rules.
- Every source file must be in a layer directory under src/
- Imports must respect the forward dependency direction
- No file exceeds 300 lines
"""

import ast
import sys
from pathlib import Path


# Layer dependencies: each layer may import from these layers
LAYER_IMPORTS = {
    "types": {"types"},
    "config": {"types", "config"},
    "utils": {"utils"},
    "providers": {"types", "config", "utils", "providers"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
}

LAYER_NAMES = set(LAYER_IMPORTS.keys())
MAX_LINES = 300
SRC_DIR = Path("src")


def get_layer_from_path(filepath: Path) -> str | None:
    """Get the layer name from a file path."""
    try:
        relative = filepath.relative_to(SRC_DIR)
        parts = relative.parts
        if len(parts) >= 2:
            layer = parts[0]
            if layer in LAYER_NAMES:
                return layer
    except ValueError:
        pass
    return None


def get_imports(filepath: Path) -> list[tuple[str, int]]:
    """Get list of imported modules and their line numbers."""
    imports = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        tree = ast.parse(content, filename=str(filepath))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append((alias.name, node.lineno))
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append((node.module, node.lineno))
    except SyntaxError:
        pass
    return imports


def check_file(filepath: Path) -> list[str]:
    """Check a single file for linting violations."""
    errors = []

    # Check file is in src/
    if not filepath.relative_to(SRC_DIR).parts:
        return errors

    # Check layer ownership
    layer = get_layer_from_path(filepath)
    if layer is None:
        errors.append(
            f"{filepath}: file must be inside a layer directory under src/"
        )
        return errors

    # Check line count
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
    if len(lines) > MAX_LINES:
        errors.append(
            f"{filepath}:{len(lines)}: file exceeds {MAX_LINES} lines ({len(lines)} lines)"
        )

    # Check imports
    imports = get_imports(filepath)
    allowed = LAYER_IMPORTS[layer]

    for module, lineno in imports:
        # Extract the top-level package name
        top_module = module.split(".")[0]

        # Check if it's a local import (starts with src.)
        if top_module == "src":
            # Extract the layer from the import
            parts = module.split(".")
            if len(parts) > 1 and parts[1] in LAYER_NAMES:
                imported_layer = parts[1]
                if imported_layer not in allowed:
                    errors.append(
                        f"{filepath}:{lineno}: illegal import from {imported_layer}; "
                        f"layer {layer} may only import from: {', '.join(sorted(allowed))}"
                    )

    return errors


def main() -> int:
    """Run the linter and return exit code."""
    all_errors = []

    # Find all .py files
    for py_file in SRC_DIR.rglob("*.py"):
        # Skip __pycache__ directories
        if "__pycache__" in py_file.parts:
            continue
        errors = check_file(py_file)
        all_errors.extend(errors)

    if all_errors:
        print("Linting failed:")
        for error in all_errors:
            print(f"  {error}")
        return 1

    print("Linting passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
