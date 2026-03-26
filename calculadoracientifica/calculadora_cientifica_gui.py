import tkinter as tk  # Biblioteca para criar interface gráfica
from calculadora import *  # Importa todas as funções (soma, seno, etc.)
import math  # Biblioteca matemática (não usada diretamente aqui, mas ok)

# Cria a janela principal
janela = tk.Tk()
janela.title("Calculadora Científica")  # Título da janela
janela.configure(bg="#1e1e1e")  # Cor de fundo (tema escuro)

# Define tamanho da janela
largura = 420
altura = 520

# Pega tamanho da tela do usuário
tela_largura = janela.winfo_screenwidth()
tela_altura = janela.winfo_screenheight()

# Calcula posição para centralizar a janela
x = (tela_largura // 2) - (largura // 2)
y = (tela_altura // 2) - (altura // 2)

# Aplica tamanho e posição
janela.geometry(f"{largura}x{altura}+{x}+{y}")

# Impede redimensionamento da janela
janela.resizable(False, False)

# Faz o layout ocupar todo espaço da janela
for i in range(6):  # 1 linha do display + 5 linhas de botões
    janela.rowconfigure(i, weight=1)

for j in range(5):  # 5 colunas de botões
    janela.columnconfigure(j, weight=1)

# Campo onde aparece o cálculo
entrada = tk.Entry(
    janela,
    font=("Arial", 20),
    bg="#252526",
    fg="white",
    borderwidth=0,
    justify="right"  # Alinha texto à direita
)

# Posiciona o display na grade
entrada.grid(row=0, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")

# Variável que guarda a expressão digitada
expressao = ""

# Função chamada ao clicar nos botões
def clicar(valor):
    global expressao
    expressao += str(valor)  # Adiciona valor na expressão
    entrada.delete(0, tk.END)  # Limpa o display
    entrada.insert(0, expressao)  # Mostra a expressão atual

# Limpa tudo
def limpar():
    global expressao
    expressao = ""
    entrada.delete(0, tk.END)

# Calcula o resultado
def calcular():
    global expressao
    try:
        resultado = eval(expressao)  # Avalia a expressão matemática
        entrada.delete(0, tk.END)
        entrada.insert(0, str(resultado))
        expressao = str(resultado)  # Atualiza expressão com resultado
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")  # Mostra erro se algo der errado
        expressao = ""

# Funções científicas

def usar_seno():
    try:
        valor = float(entrada.get())  # Pega valor do display
        entrada.delete(0, tk.END)
        entrada.insert(0, str(seno(valor)))  # Usa função importada
    except:
        entrada.insert(0, "Erro")

def usar_cosseno():
    try:
        valor = float(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(cosseno(valor)))
    except:
        entrada.insert(0, "Erro")

def usar_tangente():
    try:
        valor = float(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(tangente(valor)))
    except:
        entrada.insert(0, "Erro")

def usar_raiz():
    try:
        valor = float(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(raiz_quadrada(valor)))
    except:
        entrada.insert(0, "Erro")

def usar_log():
    try:
        valor = float(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(logaritmo(valor)))
    except:
        entrada.insert(0, "Erro")

# Potência (usa ** do Python)
def usar_potencia():
    clicar("**")

# Lista de botões (texto + função)
botoes = [
    ('C', limpar), ('√', usar_raiz), ('log', usar_log), ('^', usar_potencia), ('/', lambda: clicar('/')),
    ('7', lambda: clicar('7')), ('8', lambda: clicar('8')), ('9', lambda: clicar('9')), ('*', lambda: clicar('*')), ('sin', usar_seno),
    ('4', lambda: clicar('4')), ('5', lambda: clicar('5')), ('6', lambda: clicar('6')), ('-', lambda: clicar('-')), ('cos', usar_cosseno),
    ('1', lambda: clicar('1')), ('2', lambda: clicar('2')), ('3', lambda: clicar('3')), ('+', lambda: clicar('+')), ('tan', usar_tangente),
    ('0', lambda: clicar('0')), ('.', lambda: clicar('.')), ('(', lambda: clicar('(')), (')', lambda: clicar(')')), ('=', calcular),
]

# Posição inicial dos botões
linha = 1
coluna = 0

# Criação dos botões
for texto, comando in botoes:

    # Define cores especiais
    if texto == "=":
        bg_cor = "#28a745"  # Verde (igual)
        active_cor = "#218838"
    elif texto == "C":
        bg_cor = "#dc3545"  # Vermelho (limpar)
        active_cor = "#c82333"
    else:
        bg_cor = "#3e3e3e"  # Cinza padrão
        active_cor = "#505050"

    # Cria botão
    tk.Button(
        janela,
        text=texto,
        font=("Arial", 14),
        bg=bg_cor,
        fg="white",
        activebackground=active_cor,
        command=comando
    ).grid(row=linha, column=coluna, padx=5, pady=5, sticky="nsew")

    # Avança coluna
    coluna += 1

    # Quebra linha após 5 colunas
    if coluna > 4:
        coluna = 0
        linha += 1

# Inicia a interface
janela.mainloop()