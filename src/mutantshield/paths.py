from __future__ import annotations

import os
from pathlib import Path


def lab_root(base: Path | None = None) -> Path:
    env = (os.environ.get("MUTANTSHIELD_LAB_DIR") or "").strip()
    root = Path(env) if env else (base or Path.cwd() / "lab_workspace")
    root.mkdir(parents=True, exist_ok=True)
    return root.resolve()


def canary_dir(root: Path | None = None) -> Path:
    destino = (root or lab_root()) / ".mutantshield_canary"
    destino.mkdir(parents=True, exist_ok=True)
    return destino


def evidence_dir(root: Path | None = None) -> Path:
    destino = (root or lab_root()) / "evidence"
    destino.mkdir(parents=True, exist_ok=True)
    return destino
