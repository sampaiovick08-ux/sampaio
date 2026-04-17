import random

print("-" * 50)
print("                  PERSONAGEM")
print("-" * 50)
print()
nome = input ("Olá, Qual é seu nome?: ")
print()

classe = input ("Agora me diga sua Classe: ")
print()

print ("Bem-vindo(a), " + nome + ", Bravo(a) " + classe)
print()

print("=" * 50)
print()

print("-" * 50)
print("               NÍVEIS DE PODERES")
print("-" * 50)
print()

nivel = int (input("Sr(a), " + classe + ", Qual é seu nível: "))
print()

if nivel > 0 and nivel < 101:
    print("Bom nível, continue sua jornada")
else:
    print("tttttttttttch, esse não pode ser seu nível! Seu nível agora será")
    nivel = 1
print()

hp = nivel * 50

print ("De acordo com seu nível, seu hp é:" , hp)
print()

mana = nivel * 30

print ("e sua mana é:" , mana)
print()

print("=" * 50)
print()

print("-" * 50)
print("                   COMPRAS")
print("-" * 50)
print()

if nivel <= 10:
    print(" Seu nível é " , nivel ,", Você ainda é fraco, precisa compra mais de 5 poções")
elif nivel >= 11 and nivel <= 49:
    print("Seu nível é " , nivel , ", Você é forte, mas ainda precisa de pelo menos 3 poções")
else:
    print("Seu nível é " , nivel , ", Você já muito forte!! Não precisa de poções")
print()

ouro = 100.50

print("Você tem" , ouro , "de ouro!")
print()



poção = 12.30

print("cada poções custa" , poção)
print()

compra = int (input("Quantas poções você quer comprar?: "))
print()
if compra > 0:
    print()
else:
    print("Não pode ser" , compra)
    compra = 0
    
soma = compra * poção

print()

if ouro >= soma:
    gasto = ouro - soma
    gasto = round(gasto, 2)
    print()
    print("Você comprou:" , compra , "poções, e seu troco é:" , round(gasto, 2))
else: 
    print()
    print("Você não tem dinheiro pra tudo isso!!")
    compra = 0
    gasto = 0



print()
print()
print()

print("=" * 50)
print()
print()

print("=" * 50)
print("                     ficha")
print("Nome: " + nome)
print("classe: " + classe)
print("-" * 50)
print("Nível: " , nivel)
print("Hp: " , hp)
print("Mana: " , mana)
print("-" * 50)
print("Moedas: " , gasto)
print("Poções: " , compra)

print()
print()
print()

print("AAAAAAHHHHH")
print("Um mostro apareceu!! Oque você vai fazer?")
print()
print()
vida_m = 40
print(f"Vida inicial do monstro: {vida_m}")


for tentativas in range (0, 3):
    print(f'O monstro tem {vida_monstro} restante')
    escolha = input ("1: ATACAR   2: MAGIA   3: FUGIR  =  ")
    
    if escolha == "1" or escolha == "fugir":
        print("Você fugiu!!")
        break 

        rolar = input ("       'coloque uma letra aleatoria pra rodar o dado' ")
        dado = random.randint(1, 20)
        vida_monstro -= dadof
        print(f'vc deu {dado} de dano')
        print()
        
    elif escolha == "1" or escolha == "atacar":
        print("Você vai atacar o mostro role o dado")
        print()
        rolar = input ("Precisone a tecla ESPAÇO para rolar o dado")
        while True:  

        dado = random.randint(1, 20)
        mana -= 20
        vida_monstro -= dado
        print(f'vc deu {dado} de dano')
        print()

    else:
        print("Para você consiguir fugir precisa rolar o dado")
        print()
        rolar = input ("       'coloque uma letra aleatoria pra rodar o dado' ")
        print()
        dado = random.randint(1, 20)
        print(                 dado     )
        print()
        if dado >= 10:
            print("Você tirou mais que 10, você consegue!")
            print()
            print("VOCÊ FUGIU!!!")
        else:
            print("Você tirou menos que 10, você não consegue")
            print()
            print("O MONSTRO TE PEGOU")
            print()
            print("GAME OVER.")
            print()