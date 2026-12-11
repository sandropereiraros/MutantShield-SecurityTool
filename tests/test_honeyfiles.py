import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from mutantshield.honeyfiles import desplegar, evaluar
from mutantshield.watch import ciclo


class HoneyfilesTests(unittest.TestCase):
    def test_despliega_y_detecta_modificacion(self) -> None:
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            inventario = desplegar(base)
            self.assertEqual(len(inventario), 3)
            self.assertTrue(all(item.path.is_file() for item in inventario))

            inventario[0].path.write_text("tamper", encoding="utf-8")
            resultado = ciclo(base)
            estados = {h["path"]: h["estado"] for h in resultado["hallazgos"]}
            self.assertEqual(estados[str(inventario[0].path)], "modificado")
            self.assertTrue(any(h["estado"] == "intacto" for h in evaluar(base)))
