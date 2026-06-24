"""Render a human-readable environment promotion plan from an EnvOps manifest."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any



def load_manifest(path: Path) -> dict[str, Any]:
    """Load the small EnvOps manifest format used by this toolkit.

    The parser intentionally supports the simple nested key/value shape in
    examples/envops.yml so the product can run without third-party packages.
    """

    environments: dict[str, dict[str, str]] = {}
    current_environment: str | None = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#") or line == "environments:":
            continue

        if line.startswith("  ") and not line.startswith("    ") and line.endswith(":"):
            current_environment = line.strip()[:-1]
            environments[current_environment] = {}
            continue

        if line.startswith("    ") and current_environment is not None and ":" in line:
            key, value = line.strip().split(":", 1)
            environments[current_environment][key] = value.strip().strip('"')
            continue

        raise ValueError(f"unsupported manifest line: {raw_line}")

    if not environments:
        raise ValueError("manifest must contain an environments mapping")
    return {"environments": environments}


def render_plan(manifest: dict[str, Any]) -> str:
    environments = manifest["environments"]
    lines = ["Adzoria EnvOps promotion plan", "================================"]
    for name in ("dev", "staging", "prod"):
        config = environments.get(name)
        if config is None:
            continue
        lines.extend(
            [
                f"\n{name.upper()}",
                f"- branch: {config['branch']}",
                f"- backend: {config['backend_id']}",
                f"- data policy: {config['data_policy']}",
                f"- promoted from: {config.get('promoted_from', 'manual source of truth')}",
            ]
        )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render an EnvOps environment plan.")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--json", action="store_true", help="Print normalized JSON instead of text")
    args = parser.parse_args()

    manifest = load_manifest(args.manifest)
    if args.json:
        print(json.dumps(manifest, indent=2, sort_keys=True))
    else:
        print(render_plan(manifest))


if __name__ == "__main__":
    main()
