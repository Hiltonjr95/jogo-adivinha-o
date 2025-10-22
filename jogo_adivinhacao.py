import random
numero_secreto = random.randint(1,10)
palpite = 0
tentativas = 5

while tentativas > 0 and tentativas <= 5 :
    palpite = (input("Digite seu palpite: "))
    
    if not palpite.isdigit():
        print("Entrada inválida, digite um número válido! ")
        continue
    palpite = int(palpite)
    
    if palpite < 1 or palpite > 10 :
        print("Digite um número entre 1 e 10!")
        continue
    tentativas -= 1

    if palpite < numero_secreto:
        print("Tente um número maior!")
    elif palpite > numero_secreto:
        print("Tente um número menor!")  
    elif palpite == numero_secreto:  
        print("Parabéns voce acertou em ", tentativas , "tentativas")
        break
    print("Tentativas restantes", tentativas)
else:
    print("Voce nao tem mais tentantivas restantes GAME OVER.")
    