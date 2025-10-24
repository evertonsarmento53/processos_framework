# Content for /processos_framework/processos_framework/tests/test_examples.py
import sys
from pathlib import Path
# adiciona a raiz do projeto ao sys.path para que 'src' seja importável
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import unittest
from src.examples.example_processes import calcular_pnl, calcular_var, buscar_curva_futura


class TestExampleProcesses(unittest.TestCase):

    def test_calcular_pnl(self):
        # Test the calcular_pnl function with sample data
        result = calcular_pnl(1000, 200)
        expected = 800  # Example expected value
        self.assertEqual(result, expected)

    def test_calcular_var(self):
        # Test the calcular_var function with sample data
        result = calcular_var([100, 200, 300])
        expected = 100  # Example expected value
        self.assertEqual(result, expected)

    def test_buscar_curva_futura(self):
        # Test the buscar_curva_futura function with sample data
        result = buscar_curva_futura('2023-10-01')
        expected = {'data': '2023-10-01', 'valor': 150}  # Example expected value
        self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()