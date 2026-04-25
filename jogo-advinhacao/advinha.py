# Crie um jogo que adivinhe um número entre 1 e 100. O programa deve gerar um número aleatório e o usuário deve tentar adivinhá-lo. O programa deve fornecer feedback se o palpite do usuário é muito baixo, muito alto ou correto. O jogo continua até que o usuário adivinhe o número corretamente.
import random

numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    palpite = int(input("Tente adivinhar o número (entre 1 e 100): "))
    tentativas += 1

    if palpite < numero_secreto:
        print("Muito baixo! Tente novamente.")
    elif palpite > numero_secreto:
        print("Muito alto! Tente novamente.")
    else:
        print(f"Parabéns! Você adivinhou o número {numero_secreto} em {tentativas} tentativas.")
        break