import random

# Desenhos da forca para cada estágio de erro
forca_desenhos = [
    """
     ___
     |     |
     |     
     |    
     |    
    |
    """,
    """
     ___
     |     |
     |     O
     |    
     |    
    |
    """,
    """
     ___
     |     |
     |     O
     |     |
     |    
    |
    """,
    """
     ___
     |     |
     |     O
     |    /|
     |    
    |
    """,
    """
     ___
     |     |
     |     O
     |    /|\\
     |    
    |
    """,
    """
     ___
     |     |
     |     O
     |    /|\\
     |    / 
    |
    """,
    """
     ___
     |     |
     |     O
     |    /|\\
     |    / \\
    |
    """
]

# Lista de palavras para sorteio
lista_de_palavras = [
    "circo", "teatro", "ilha", "praça", "balada",
    "terminal rodoviario", "aeroporto", "parque de diversoes", "restaurante"
]

# Sorteia uma palavra aleatória e inicializa variáveis
palavra_secreta = random.choice(lista_de_palavras)
tracos = ["_" if letra != " " else " " for letra in palavra_secreta]

tentativas = 0
limite_tentativas = 6
letras_chutadas = []

# Loop principal do jogo
while "_" in tracos and tentativas <= limite_tentativas:
    print(forca_desenhos[tentativas])  # Mostra boneco conforme erros
    print("\nPalavra: ", " ".join(tracos))
    print("Letras já chutadas:", ", ".join(letras_chutadas))
    print("Tentativas restantes:", limite_tentativas - tentativas)

    letra = input("Digite uma letra: ").lower()

    if len(letra) != 1 or not letra.isalpha():
        print("Digite apenas uma letra válida.")
        continue

    if letra in letras_chutadas:
        print("Você já tentou essa letra.")
        continue

    letras_chutadas.append(letra)

    if letra in palavra_secreta:
        for i in range(len(palavra_secreta)):
            if palavra_secreta[i] == letra:
                tracos[i] = letra
        print("Boa!")
    else:
        tentativas += 1
        print("Letra não encontrada.")

# Mostra o boneco final e resultado
print(forca_desenhos[min(tentativas, limite_tentativas)])
if "_" not in tracos:
    print("\nParabéns! Você venceu! 🎉")
    print("A palavra era:", palavra_secreta)
else:
    print("\nVocê perdeu! 😢")
    print("A palavra era:", palavra_secreta)