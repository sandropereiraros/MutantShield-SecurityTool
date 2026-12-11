"""Timeline forense local (PRE/POST) con integridad HMAC."""

from __future__ import annotations

import hashlib
import hmac
import json
import platform
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .paths import evidence_dir, lab_root


def _clave(root: Path) -> bytes:
    material = f"{root}|{platform.node()}|MutantShield-Timeline-v2.16.2.2"
    return hashlib.sha256(material.encode("utf-8")).digest()


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _ruta_timeline(root: Path) -> Path:
    return evidence_dir(root) / "timeline.jsonl"


def registrar(
    evento: str,
    *,
    fase: str,
    detalle: dict[str, Any] | None = None,
    base: Path | None = None,
) -> dict[str, Any]:
    """Añade un evento firmado. `fase` debe ser PRE o POST."""
    if fase not in {"PRE", "POST"}:
        raise ValueError("fase debe ser PRE o POST")
    root = lab_root(base)
    registro = {
        "ts_utc": _utc_now(),
        "evento": evento,
        "fase": fase,
        "host": platform.node(),
        "release": "2.16.2.2",
        "detalle": detalle or {},
    }
    firma = hmac.new(
        _clave(root),
        json.dumps(registro, sort_keys=True, separators=(",", ":")).encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    registro["firma"] = firma
    ruta = _ruta_timeline(root)
    with ruta.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(registro, ensure_ascii=False) + "\n")
    return registro


def leer(base: Path | None = None) -> list[dict[str, Any]]:
    root = lab_root(base)
    ruta = _ruta_timeline(root)
    if not ruta.is_file():
        return []
    eventos: list[dict[str, Any]] = []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea:
            continue
        eventos.append(json.loads(linea))
    return eventos
