status = 1 #1: fora da conta, 2: dentro da conta
username = ''
password = ''
saldo = 0.00 
while True:


    while status == 1:
        acao = input("O que você quer fazer?\n1: Criar conta\n2: Login\n3: Desligar\n")

        if acao == "1": #sou iniciante, tô na base da gambiarra, por favor, não julgue, apenas avalie e crie conhecimento útil para mim
            username = input("escolha seu nome de usuário: ")
            password = input("escolha sua senha: ")
            status = 2
            break

        if acao == "2":
            login_username = input('Digite seu nome de usuário: ')
            if login_username != username:
                print('Usuário não existe.')
            else:
                tentativas_login = 3
                for i in range(3):
                    login_password = input('digite sua senha: ')
                    if login_password == password:
                        if password != '':
                            print('Você entrou na sua conta')
                            status = 2
                            break
                        else:
                            print("Crie uma conta antes")
                            break
                    tentativas_login -= 1
                    print(f'A senha está incorreta, você tem mais {tentativas_login} tentativas.')
                    if tentativas_login == 0:
                        print('Sua conta foi bloqueada.')
                        exit()

        if acao != "1" and acao != "2" and acao != "3":
                print('Ação inválida.')
        if acao == '3':
            exit()


    saque = 0

    while status == 2:
        print('MENU PRINCIPAL') # eu estou imaginando um front-end
        acao_menu = int(input('O que deseja fazer?\n1: Ver Saldo\n2: Depositar\n3: Sacar\n0: Sair\n'))

        if acao_menu == 3:
            while True:
                saque = float(input('Quanto você quer sacar?\nR$'))
                if saque >= 0 and saque <= saldo:
                    saldo = saldo - saque
                    break
                else:
                    print('Número inválido.')

            

        if acao_menu == 2:        
            while True:
                deposito = float(input('Quanto você quer depositar?\nR$'))
                if deposito >= 0:
                    saldo = saldo + deposito
                    break
                else:
                    print('Número inválido.')

        if acao_menu == 1:
            print(f'Saldo:\nR${saldo}')

        if acao_menu == 0:
            status = 1

