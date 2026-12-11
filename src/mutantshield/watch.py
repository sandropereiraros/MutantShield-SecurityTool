"""Ciclo de vigilancia de honeyfiles y registro PRE/POST."""

from __future__ import annotations

from pathlib import Path

from . import forensics, honeyfiles


def ciclo(base: Path | None = None) -> dict[str, object]:
    inventario = honeyfiles.desplegar(base)
    forensics.registrar(
        "vigilancia_honeyfiles",
        fase="PRE",
        detalle={"canarios": len(inventario)},
        base=base,
    )
    hallazgos = honeyfiles.evaluar(base)
    alertas = [h for h in hallazgos if h["estado"] != "intacto"]
    forensics.registrar(
        "vigilancia_honeyfiles",
        fase="POST",
        detalle={"alertas": len(alertas), "estados": [h["estado"] for h in hallazgos]},
        base=base,
    )
    return {
        "canarios": len(inventario),
        "hallazgos": hallazgos,
        "alertas": alertas,
    }
