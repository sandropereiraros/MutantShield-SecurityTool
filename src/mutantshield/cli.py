from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__, honeyfiles, watch
from .paths import lab_root


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mutantshield",
        description="MutantShield — deception local y trazabilidad forense (lab).",
    )
    lab = argparse.ArgumentParser(add_help=False)
    lab.add_argument("--lab-dir", type=Path, default=None, help="Directorio de laboratorio")
    sub = parser.add_subparsers(dest="comando", required=True)
    sub.add_parser("version", help="Muestra la versión de release")
    sub.add_parser("deploy", parents=[lab], help="Despliega honeyfiles en el directorio de lab")
    sub.add_parser("watch", parents=[lab], help="Evalúa señuelos y escribe timeline PRE/POST")
    sub.add_parser("status", parents=[lab], help="Muestra el estado de los honeyfiles")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    base = lab_root(getattr(args, "lab_dir", None))
    if args.comando == "version":
        print(__version__)
        return 0
    if args.comando == "deploy":
        items = honeyfiles.desplegar(base)
        print(json.dumps([{"path": str(i.path), "sha256": i.sha256} for i in items], indent=2))
        return 0
    if args.comando == "watch":
        resultado = watch.ciclo(base)
        print(json.dumps(resultado, indent=2))
        return 2 if resultado["alertas"] else 0
    if args.comando == "status":
        print(json.dumps(honeyfiles.evaluar(base), indent=2))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
