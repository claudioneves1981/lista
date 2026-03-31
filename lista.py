import os

lista = []

while True:
    print("Selecione uma opção:")
    opcao = input("[i]nserir, [a]pagar, [l]istar:")
    os.system("clear")
    if opcao == "i":
        valor = input("Digite um valor para inserir na lista: ")
        lista.append(valor)
    elif opcao == "a":
        indice_str = input("Digite o índice do valor a ser apagado: ")
        os.system("clear")
        try:
            indice = int(indice_str)
            del lista[indice]
        except (ValueError, IndexError):
            print("Índice inválido. Tente novamente.")
    elif opcao == "l":
        print("Lista atual:")
        if not lista:
            print("A lista está vazia.")
        for i, valor in enumerate(lista):
            print(f"{i}: {valor}")
    else:
        print("por favor, escolha i , a ou l")
        os.system("clear")          