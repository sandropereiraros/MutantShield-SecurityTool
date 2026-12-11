import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from mutantshield.forensics import leer, registrar


class ForensicsTests(unittest.TestCase):
    def test_timeline_pre_post(self) -> None:
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            registrar("prueba", fase="PRE", detalle={"n": 1}, base=base)
            registrar("prueba", fase="POST", detalle={"n": 2}, base=base)
            eventos = leer(base)
            self.assertEqual([e["fase"] for e in eventos], ["PRE", "POST"])
            self.assertTrue(all(e.get("firma") for e in eventos))
