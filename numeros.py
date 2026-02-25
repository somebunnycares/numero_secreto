tentativas = 5 # número default de tentativas
# Importar a biblioteca random para gerar números aleatórios
import random

# loop para o jogo
while True:

    # Saudação e escolha de dificuldade
    print("Bem-vindo ao jogo de adivinhação!")
    dificuldade = input("Escolha a dificuldade (f/m/d): ")

    # Verificar se a dificuldade escolhida é válida
    if dificuldade.lower() not in ["f", "m", "d"]:
        print("Dificuldade inválida. Por favor, escolha entre 'f', 'm' ou 'd'.")

    # baseia a dificuldade escolhida para definir o número máximo e as tentativas
    if dificuldade.lower() == "f": num_max = 10; tentativas = 5
    elif dificuldade.lower() == "m": num_max = 30; tentativas = 10
    elif dificuldade.lower() == "d": num_max = 50; tentativas = 15

    # Gerar um número aleatório entre 1 e num_max
    numero_aleatorio = random.randint(1, num_max)

# O jogador tem {tentativas} tentativas para adivinhar o número secreto
    for i in range(1, tentativas + 1):

        # Solicitar ao jogador que digite seu palpite
        resposta = int(input("Digite seu palpite: "))

        # Verificar se o palpite do jogador é igual ao número secreto
        if resposta == numero_aleatorio:
            print(f"\nParabéns! Você acertou o número secreto em {i} tentativas!")
            break
        # Verificar se o palpite do jogador é menor ou maior que o número secreto
        elif resposta < numero_aleatorio:
            print(f"\nO número secreto é maior. Você ainda tem {tentativas - i} tentativas.")
        else:        
            print(f"\nO número secreto é menor. Você ainda tem {tentativas - i} tentativas.")

    # Verificar se o jogador não acertou o número secreto após as 5 tentativas
    if resposta != numero_aleatorio:
        print(f"Que pena, você errou. O número secreto era: {numero_aleatorio}.")
    
    # Perguntar ao jogador se ele deseja jogar novamente
    jogar_novamente = input("Deseja jogar novamente? (s/n): ")
    # Se o jogador não quiser jogar novamente, encerrar o jogo
    if jogar_novamente.lower() != 's':
        print("\nObrigado por jogar! Até a próxima!")
        break