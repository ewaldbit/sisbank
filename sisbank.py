menu = """
######### Menu Principal ########

Selecione um opção no teclado:

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

#################################
=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Efetuado um depósito no valor: R$ {valor:.2f}\n"
            print("\n************************************************")
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
            print("************************************************")

        else:
            print("\nOperação falhou! O valor informado é inválido (Informe um valor positivo).")

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saques:
            print("Não foi possível completar esta operação! Número máximo de saques excedido.")
            print(f"Número de saques permitidos: {LIMITE_SAQUES}")
            print(f"Número de saques realizados: {numero_saques}")
            

        elif excedeu_limite:
            print("Não foi possível completar esta operação! O valor limite de saque é de de R$ 500,00.")
            print(f"Você tentou sacar R$ {valor:.2f}, o que excede o limite.")

        elif excedeu_saldo:
            print("Não foi possível completar esta operação! Saldo insuficiente.")
            print(f"Você tentou sacar R$ {valor:.2f}, mas seu saldo é de R$ {saldo:.2f}.")
            

        elif valor > 0:
            saldo -= valor
            extrato += f"Efetuado um saque no valor: R$ {valor:.2f}\n"
            numero_saques += 1
            print("\n********************************************")
            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
            print("********************************************")

        else:
            print("\nNão foi possível completar esta operação! O valor informado é inválido (Informe um valor positivo).")


    elif opcao == "e":
        print("\n================ EXTRATO ================")
        print("\nNão foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("\n==========================================")

    elif opcao == "q":
        print("\n*************************************************************")
        print("Obrigado por utilizar nosso sistema bancário. Volte sempre!")
        print("*************************************************************")
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")