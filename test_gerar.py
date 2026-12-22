import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from gerar import CAMPOS, ROOT, ler_dados, renderizar


class ReguaTest(unittest.TestCase):
    def test_base_e_taxonomia(self):
        casos = ler_dados(ROOT / "dados/humanoides.csv")
        self.assertEqual(len(casos), 8)
        pagina = renderizar(casos)
        self.assertIn("Distribuição dos 8 casos", pagina)
        self.assertEqual(pagina.count("<meter "), 4)
        self.assertEqual(pagina.split("<ol>")[1].split("</ol>")[0].count("<li>"), 8)
        self.assertEqual(pagina.count("scope='row'"), 8)
        self.assertIn("2026-12-22", pagina)

    def test_escape(self):
        caso = ler_dados(ROOT / "dados/humanoides.csv")[0]
        caso["modelo"] = "<script>alert(1)</script>"
        pagina = renderizar([caso])
        self.assertNotIn("<script>", pagina)
        self.assertIn("&lt;script&gt;", pagina)

    def test_recusa_url_invalida_e_duplicata(self):
        caso = ler_dados(ROOT / "dados/humanoides.csv")[0]
        with TemporaryDirectory() as pasta:
            tabela = Path(pasta) / "teste.csv"
            for casos, mensagem in (
                ([dict(caso, oferta="javascript:alert(1)")], "HTTPS"),
                ([caso, caso], "duplicado"),
            ):
                with self.subTest(mensagem=mensagem):
                    with tabela.open("w", encoding="utf-8", newline="") as arquivo:
                        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
                        escritor.writeheader()
                        escritor.writerows(casos)
                    with self.assertRaisesRegex(ValueError, mensagem):
                        ler_dados(tabela)


if __name__ == "__main__":
    unittest.main()
