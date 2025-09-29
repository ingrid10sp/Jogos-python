import random

print("=== Jokenpô ===")

opcoes = ["pedra", "papel", "tesoura"]

while True:
    jogador = input("\nEscolha: pedra, papel ou tesoura (ou digite 'sair' para encerrar): ").lower()

    if jogador == "sair":
        print("Jogo encerrado. Até a próxima! 👋")
        break

    if jogador not in opcoes:
        print("Escolha inválida! Tente novamente.")
        continue

    computador = random.choice(opcoes)

    print("Você escolheu:", jogador)
    print("Computador escolheu:", computador)

    if jogador == computador:
        print("Empate!")
    elif (jogador == "pedra" and computador == "tesoura") \
         or (jogador == "tesoura" and computador == "papel") \
         or (jogador == "papel" and computador == "pedra"):
         print("Você ganhou! 🎉")
    else:
         print("Você perdeu! 😢")
