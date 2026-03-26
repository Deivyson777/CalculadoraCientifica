import math  # Importa biblioteca matemática para funções como raiz, seno, log, etc.

# Função de soma
def soma(a, b):
    """Retorna a soma de dois números"""  # Docstring explicando a função
    return a + b  # Retorna o resultado da soma

# Função de subtração
def subtracao(a, b):
    """Retorna a subtração de dois números"""
    return a - b  # Retorna a diferença entre os números

# Função de multiplicação
def multiplicacao(a, b):
    """Retorna a multiplicação de dois números"""
    return a * b  # Retorna o produto

# Função de divisão
def divisao(a, b):
    """Retorna a divisão de dois números"""
    if b == 0:  # Verifica se o divisor é zero
        raise ValueError("Divisão por zero")  # Lança erro (importante para testes)
    return a / b  # Retorna o resultado da divisão

# Função de potência
def potencia(a, b):
    """Retorna a potência"""
    return a ** b  # Eleva 'a' à potência de 'b'

# Função de raiz quadrada
def raiz_quadrada(x):
    """Retorna a raiz quadrada"""
    if x < 0:  # Verifica se o número é negativo
        raise ValueError("Raiz de número negativo")  # Evita erro matemático
    return math.sqrt(x)  # Calcula a raiz usando a biblioteca math

# Função seno (em graus)
def seno(x):
    """Retorna o seno (graus)"""
    return math.sin(math.radians(x))  
    # Converte graus para radianos e calcula o seno

# Função cosseno (em graus)
def cosseno(x):
    """Retorna o cosseno (graus)"""
    return math.cos(math.radians(x))  
    # Converte graus para radianos e calcula o cosseno

# Função tangente (em graus)
def tangente(x):
    """Retorna a tangente (graus)"""
    return math.tan(math.radians(x))  
    # Converte graus para radianos e calcula a tangente

# Função logaritmo base 10
def logaritmo(x):
    """Retorna log base 10"""
    if x <= 0:  # Log não existe para zero ou negativo
        raise ValueError("Log de número inválido")  # Tratamento de erro
    return math.log10(x)  # Calcula log base 10