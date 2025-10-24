# Content for /processos_framework/processos_framework/tests/test_examples.py
import sys
from pathlib import Path
import unittest

# garante que 'src' esteja no path (conftest.py também pode fazer isso)
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from src.processos.base import Processos


class DummyProcess(Processos):
    """Implementação mínima para testar o contrato da base Processos."""
    def buscar_dados(self, *args, **kwargs):
        return {"dummy": True}

    def tratar_dados(self, *args, **kwargs):
        return True

    def testar_entrada(self, *args, **kwargs):
        return True

    def aplicar_metodologia(self, *args, **kwargs):
        return {"resultado": "ok"}

    def testar_saida(self, *args, **kwargs):
        return True

    def enviar_relatorio(self, *args, **kwargs):
        return True

    def salvar_dados(self, *args, **kwargs):
        return True


class TestBaseProcess(unittest.TestCase):

    def setUp(self):
        self.processo = DummyProcess(id_processo=1, cron_processo='* * * * *',
                                     status_processo='iniciado', codigo_status_processo=200)

    def test_buscar_dados(self):
        dados = self.processo.buscar_dados()
        self.assertIsNotNone(dados)

    def test_tratar_dados(self):
        resultado = self.processo.tratar_dados()
        self.assertTrue(resultado)

    def test_testar_entrada(self):
        entrada_valida = self.processo.testar_entrada('entrada_exemplo')
        self.assertTrue(entrada_valida)

    def test_aplicar_metodologia(self):
        resultado = self.processo.aplicar_metodologia()
        self.assertIsNotNone(resultado)

    def test_testar_saida(self):
        saida_valida = self.processo.testar_saida('saida_exemplo')
        self.assertTrue(saida_valida)

    def test_enviar_relatorio(self):
        resultado = self.processo.enviar_relatorio()
        self.assertTrue(resultado)

    def test_salvar_dados(self):
        resultado = self.processo.salvar_dados()
        self.assertTrue(resultado)


if __name__ == '__main__':
    unittest.main()