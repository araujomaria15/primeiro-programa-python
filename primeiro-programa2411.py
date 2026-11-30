# Mensagem de boas-vindas
print("Meu Primeiro Programa")

# Variável com uma mensagem
mensagem = "Olá, mundo!"
numero = 10
print(mensagem, numero)

# Solicitando o nome do usuário
nome = input("Digite o seu nome: ")

# Exibindo saudação personalizada
print("Bem-vindo(a),", nome, "! \n\n barra n para saltar uma linha \n")
print("Você acabou de escrever seu primeiro programa Python!")

#Calculadora simples
print("\n--- Calculadora Básica ---")
num1= float(input("Digite o primeiro numero: "))
num2= float(input("Digite o segundo numero: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

print(f"Soma: {num1} + {num2} = {soma}")
print(f"Subtracao: {num1} - {num2} = {subtracao}")
print(f"Multiplicação: {num1} * {num2} = {multiplicacao}")
print(f"Divisão: {num1} / {num2} = {divisao}")

#f-string
idade = input("Digite a sua idade: ")
cidade = input("Qual é a sua cidade: ")
curso = input("Qual curso você faz? ")
print("Sua idade é ", idade," anos, sua cidade é ", cidade," e o curso que você faz é ", curso,"") 

idade = input("Digite a sua idade: ")
cidade = input("Qual é a sua cidade: ")
curso = input("Qual curso você faz? ")

print(f"Sua idade é {idade} anos, sua cidade é {cidade} e o curso que você faz é {curso}.")

#loop finito 1 até 5
contador = 1
while contador <= 5:
    print(f"Contagem: {contador}")
    contador += 1
    print("Fim do loop!")

#loop infinito
while True:
    senha = input("Digite a senha: ")
    if senha == "python123":
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta. Tente novamente.")

#MENU if, elif, else and break
while True:
    print("\n====MENU====")
    print("Digite 1 para somar 2 números\n"
    "Digite 2 para verificar se o número é par\n"
    "Digite 0 para sair do loop"
    )
    escolha = int(input("Escolha uma opção: "))

    if escolha == 1:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        soma = num1 + num2
        print("Resultado da soma: ", soma)

    elif escolha == 2:
        numero = int(input("Digite um número: "))

        if numero % 2 == 0:
            print("O número é par!")
        else:
            print("O número é ímpar!")

    elif escolha == 0:
        print("Saindo do menu...")
        break

    else:
        print("Opção inválida! Tente novamente.")
