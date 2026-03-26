from calculadora import *  # Importa todas as funções matemáticas

# Função que exibe o menu no terminal
def mostrar_menu():
    print("\n--- CALCULADORA CIENTÍFICA ---")  # Título
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Potência")
    print("6 - Raiz quadrada")
    print("7 - Seno")
    print("8 - Cosseno")
    print("9 - Tangente")
    print("10 - Logaritmo (base 10)")
    print("0 - Sair")

# Loop infinito para manter o programa rodando
while True:
    mostrar_menu()  # Mostra o menu
    opcao = input("Escolha uma opção: ")  # Lê a opção do usuário

    try:
        # Opção para encerrar o programa
        if opcao == "0":
            print("Encerrando...")
            break  # Sai do loop

        # Operações com dois números
        elif opcao in ["1", "2", "3", "4", "5"]:
            a = float(input("Digite o primeiro número: "))  # Lê primeiro número
            b = float(input("Digite o segundo número: "))   # Lê segundo número

            # Verifica qual operação foi escolhida
            if opcao == "1":
                print("Resultado:", soma(a, b))
            elif opcao == "2":
                print("Resultado:", subtracao(a, b))
            elif opcao == "3":
                print("Resultado:", multiplicacao(a, b))
            elif opcao == "4":
                print("Resultado:", divisao(a, b))
            elif opcao == "5":
                print("Resultado:", potencia(a, b))

        # Raiz quadrada (1 número)
        elif opcao == "6":
            x = float(input("Digite o número: "))
            print("Resultado:", raiz_quadrada(x))

        # Funções trigonométricas
        elif opcao in ["7", "8", "9"]:
            x = float(input("Digite o ângulo em graus: "))

            if opcao == "7":
                print("Resultado:", seno(x))
            elif opcao == "8":
                print("Resultado:", cosseno(x))
            elif opcao == "9":
                print("Resultado:", tangente(x))

        # Logaritmo
        elif opcao == "10":
            x = float(input("Digite o número: "))
            print("Resultado:", logaritmo(x))

        # Caso a opção não exista
        else:
            print("Opção inválida!")

    # Captura erros (ex: divisão por zero, número inválido)
    except ValueError as e:
        print("Erro:", e)