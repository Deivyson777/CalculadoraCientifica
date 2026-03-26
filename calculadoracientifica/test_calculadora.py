import unittest  # Biblioteca padrão do Python para testes
from calculadora import *  # Importa todas as funções a serem testadas

# Classe de testes (herda de unittest.TestCase)
class TestCalculadora(unittest.TestCase):

    # Testes da função soma
    def test_soma_valida(self):
        # Verifica se 2 + 3 = 5
        self.assertEqual(soma(2, 3), 5)

    def test_soma_negativos(self):
        # Verifica soma com números negativos
        self.assertEqual(soma(-1, -1), -2)

    # Testes da divisão
    def test_divisao_valida(self):
        # Testa divisão normal
        self.assertEqual(divisao(10, 2), 5)

    def test_divisao_por_zero(self):
        # Verifica se erro é lançado ao dividir por zero
        with self.assertRaises(ValueError):
            divisao(10, 0)

    # Testes da raiz quadrada
    def test_raiz_valida(self):
        # Raiz de 9 deve ser 3
        self.assertEqual(raiz_quadrada(9), 3)

    def test_raiz_negativa(self):
        # Deve gerar erro para número negativo
        with self.assertRaises(ValueError):
            raiz_quadrada(-4)

    # Testes do logaritmo
    def test_log_valido(self):
        # log10(100) = 2
        self.assertEqual(logaritmo(100), 2)

    def test_log_invalido(self):
        # Log de 0 deve gerar erro
        with self.assertRaises(ValueError):
            logaritmo(0)

    # Testes do seno
    def test_seno_90(self):
        # Seno de 90° ≈ 1
        self.assertAlmostEqual(seno(90), 1)

    def test_seno_0(self):
        # Seno de 0° = 0
        self.assertAlmostEqual(seno(0), 0)

# Executa os testes quando o arquivo é rodado
if __name__ == '__main__':
    unittest.main()