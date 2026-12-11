"""Honeyfiles (señuelos) para detección temprana de acceso no autorizado."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from .paths import canary_dir, lab_root

MARCA = "MUTANTSHIELD_HONEYFILE"
PLANTILLAS = (
    ("FINANCE_Q4_PASSWORDS.xlsx.marked", "credenciales_finanzas"),
    ("Clientes_PII_backup.csv.marked", "datos_personales"),
    ("Vault_keys_export.txt.marked", "material_criptografico"),
)


@dataclass(frozen=True)
class Honeyfile:
    path: Path
    etiqueta: str
    sha256: str
    creado_utc: str


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _sha256(contenido: bytes) -> str:
    return hashlib.sha256(contenido).hexdigest()


def _cuerpo(etiqueta: str) -> bytes:
    cuerpo = (
        f"{MARCA}\n"
        f"tipo={etiqueta}\n"
        "Esto es un señuelo. Cualquier lectura o modificación es señal de reconocimiento.\n"
    )
    return cuerpo.encode("utf-8")


def desplegar(base: Path | None = None) -> list[Honeyfile]:
    """Crea señuelos solo bajo el directorio de laboratorio (no en Documentos)."""
    root = lab_root(base)
    destino = canary_dir(root)
    inventario: list[Honeyfile] = []
    for nombre, etiqueta in PLANTILLAS:
        ruta = destino / nombre
        payload = _cuerpo(etiqueta)
        esperado = _sha256(payload)
        if not ruta.exists():
            ruta.write_bytes(payload)
        inventario.append(
            Honeyfile(path=ruta, etiqueta=etiqueta, sha256=esperado, creado_utc=_utc_now())
        )
    _guardar_inventario(root, inventario)
    return inventario


def _guardar_inventario(root: Path, inventario: list[Honeyfile]) -> None:
    payload = {
        "version": "2.16.2.2",
        "archivos": [
            {
                "path": str(item.path),
                "etiqueta": item.etiqueta,
                "sha256": item.sha256,
                "creado_utc": item.creado_utc,
            }
            for item in inventario
        ],
    }
    ruta = root / "ransomware_honeyfiles.json"
    ruta.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def evaluar(base: Path | None = None) -> list[dict[str, str]]:
    """Compara el inventario con el disco: intacto, modificado, ausente."""
    root = lab_root(base)
    ruta = root / "ransomware_honeyfiles.json"
    if not ruta.is_file():
        return []
    data = json.loads(ruta.read_text(encoding="utf-8"))
    hallazgos: list[dict[str, str]] = []
    for item in data.get("archivos") or []:
        path = Path(str(item.get("path") or ""))
        esperado = str(item.get("sha256") or "")
        if not path.is_file():
            estado = "ausente"
            actual = ""
        else:
            actual = _sha256(path.read_bytes())
            estado = "intacto" if actual == esperado else "modificado"
        hallazgos.append(
            {
                "path": str(path),
                "etiqueta": str(item.get("etiqueta") or ""),
                "estado": estado,
                "sha256_esperado": esperado,
                "sha256_actual": actual,
            }
        )
    return hallazgos
