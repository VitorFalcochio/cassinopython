import random
import os

def limpar_terminal():
    print("\n" * 30)


intro = """
=============================== 
        PYTHON CASINO 
===============================
"""
saldo = 1000
aposta=""
print(intro)



def pular_linha(quantidade=1):
    print("\n" * quantidade, end="")


niquel = ["🍒", "🍋","💎","7️⃣"]

dado = ["1", "2", "3", "4", "5", "6"]

caraoucoroa = ["1","2"]

def menu():
    print(f"Saldo: R$ {saldo}")
    print("[1] 🎰 Caça-níquel")
    print("[2] 🎲 Apostar no dado")
    print("[3] 🃏 Cara ou coroa")
    print("[4] 🏦 Banco")
    print("[5] 🚪 Sair")
menu()

escolha=input("Digite a sua escolha:")
pular_linha(2)
while escolha != "5":


    if escolha == "1":
        print("🎰 Caça-níquel")
        print(f"Saldo: R$ {saldo}")
        aposta=int(input("Digite o valor da sua aposta:"))
        pular_linha(1)
        if aposta > saldo:
            print("Você não tem dinheiro suficiente!")
            
        else:
    
            pular_linha(1)
            resultado1 = random.choice(niquel)
            resultado2 = random.choice(niquel)
            resultado3 = random.choice(niquel)
            print(resultado1, resultado2, resultado3)
            
            pular_linha(1)
            if resultado1 == resultado2 and resultado2 == resultado3:
                premio=aposta * 10
                print(f"Aposta: R${aposta}")
                print(f"Você ganhou: R${premio}")
                saldo += premio
            elif resultado1 == resultado2 or resultado2 == resultado3 or resultado1 == resultado3:
                premio = aposta * 2
                print(f"Você ganhou: R${premio}")
                saldo += premio
            else:
                print("Você Perdeu! 😢")
    
              
            pular_linha(1)
            saldo -= aposta
            print(f"Aposta: R${aposta}")
            print(f"Saldo: R$ {saldo}")
            
            print("Voltando para o Menu....")
            input("Pressione Enter....")
            limpar_terminal()
            pular_linha(3)
            print(intro)
            menu()
            pular_linha(1)
            escolha = input("Digite a sua escolha:")

    elif escolha == "2":
        print("🎲 JOGO DO DADO")

        print(f"Saldo: R$ {saldo}")
        numero_escolhido=input("Digite um número de 1 a 6:")
        if int(numero_escolhido) < 1 or int(numero_escolhido) > 6:
            input("Escolha um número de 1 a 6:")
        apostadado=int(input("Quanto deseja apostar?"))
        pular_linha(1)
        if apostadado > saldo:
            print("Você não tem dinheiro suficiente")
        else:
            pular_linha(1)
            valordado=random.choice(dado)
            pular_linha(1)
            print(f"🎲 Resultado: {valordado}")
            pular_linha(1)
            if numero_escolhido == valordado:
                premiodado=apostadado * 10
                print(f"Aposta: R${apostadado}")
                print(f"Você ganhou: R${premiodado}")
                saldo += premiodado
                pular_linha(2)
            else:
                print("Você Perdeu! 😢")
                saldo -= apostadado
                print(f"Aposta: R${apostadado}")
            pular_linha(2)
        
        
        print("Voltando para o Menu....")
        input("Pressione Enter....")
        limpar_terminal()
        pular_linha(3)
        print(intro)
        menu()
        pular_linha(1)
        escolha = input("Digite a sua escolha:")

    elif escolha == "3":
        print("🃏 CARA OU COROA")

        pular_linha(1)
        print(f"Saldo: R$ {saldo}")
        pular_linha(1)

        print("Escolha:")
        pular_linha(1)
        print("[1] Cara")
        print("[2] Coroa")
        pular_linha(1)
        escolha_moeda=input("Digite a sua escolha:")
        pular_linha(1)
        aposta_moeda=int(input("Quanto deseja apostar:"))
        pular_linha(1)
        random.choice(caraoucoroa)
        print("Jogando moeda...")
        pular_linha(1)

        resultado_moeda=(random.choice(caraoucoroa))
        print(f"🃏 Resultado: {resultado_moeda}")
        if resultado_moeda == escolha_moeda:
            premio_moeda = aposta_moeda * 2
            print(f"Aposta: R${aposta_moeda}")
            pular_linha(1)
            print(f"Você ganhou: R${premio_moeda}")
            print("Você ganhou parabéns!")
            saldo += premio_moeda
        else:
            print("Você Perdeu! 😢")
            saldo -= aposta_moeda
            print(f"Aposta: R${aposta_moeda}")
        pular_linha(2)
    
    print("Voltando para o Menu....")
    input("Pressione Enter....")
    limpar_terminal()
    pular_linha(3)
    print(intro)
    menu()
    pular_linha(1)
    escolha = input("Digite a sua escolha:")







