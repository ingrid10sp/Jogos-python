import random  # Importa no começo do código

print("SLOT GAME")
print("Bem vindo(a) ao jogo!")

lista_de_emojis = ["🍒", "🍋", "🍉", "⭐", "🔔", "💎"]

while True:
    comando = input("Pressione Enter para jogar ou digite 'sair' para encerrar: ").strip().lower()
    
    if comando == "sair":
        print("Jogo encerrado. Obrigado por jogar! 👋")
        break

    emoji1 = random.choice(lista_de_emojis)
    emoji2 = random.choice(lista_de_emojis)
    emoji3 = random.choice(lista_de_emojis)

    print(f"\n🎰 {emoji1} | {emoji2} | {emoji3} 🎰\n")

    if emoji1 == emoji2 == emoji3:
        print("Parabéns, você venceu! 🎉")
        break
    elif emoji1 == emoji2 or emoji2 == emoji3 or emoji1 == emoji3:
        print("Quase lá, tente mais uma vez!")
    else:
        print("Tente novamente!")
