import sqlite3
conexao = sqlite3.connect("banco.db")
comando = conexao.cursor()
comando.execute("""CREATE TABLE IF NOT EXISTS BANCO (
    username TEXT UNIQUE,
    password TEXT,
    saldo REAL DEFAULT 0
    )"""
)
conexao.commit()
status = 1 #1: fora da conta, 2: dentro da conta
username = ''
password = ''
saldo = 0.00 
while True:
    while status == 1:
        acao = input("O que você quer fazer?\n1: Criar conta\n2: Login\n3: Desligar\n")

        if acao != "1" and acao != "2" and acao != "3":
            print('Ação inválida.')
        if acao == '3':
            exit()

        while acao == "1":
            username = input("Escolha seu nome de usuário: ")
            while username == "":
                print("Nome de usuário inválido.")
                username = input("Escolha seu nome de usuário: ")
            password = input('Escolha sua senha: ')
            while password == "":
                print("Senha inválida")
                password = input('Escolha sua senha: ')
            try:
                comando.execute("INSERT INTO BANCO (username, password) VALUES (?, ?)", (username, password))
                conexao.commit()
                usuario = username
                status = 2
                
                break

            except sqlite3.IntegrityError:
                print("Esse nome de usuário já está sendo utilizado.")
                break
    

        if acao == "2":
            login_username = input('Digite seu nome de usuário: ')
            comando.execute("SELECT username FROM BANCO WHERE username = ?", (login_username,))
            resultado = comando.fetchone()
            if resultado is not None:
                usuario = login_username
                tentativas_login = 3
                for i in range(3):
                    login_password = input('Digite sua senha: ')
                    if login_password != '':
                        comando.execute("SELECT password FROM BANCO WHERE username = ? AND password = ?", (login_username, login_password))
                        resultado = comando.fetchone()
                        if resultado is not None:
                            status = 2
                            break
                        else:
                            tentativas_login -= 1
                            print(f'A senha está incorreta, você tem mais {tentativas_login} tentativas.')
                            if tentativas_login == 0:
                                print('Sua conta foi bloqueada.')
                                exit()
                    else:
                        print("Senha vazia")
                        break
            else:
                print("Esse usuário não existe")




#menu dentro da conta
    while status == 2:
        print('MENU PRINCIPAL') # eu estou imaginando um front-end
        acao_menu = int(input('O que deseja fazer?\n1: Ver Saldo\n2: Depositar\n3: Sacar\n0: Sair\n'))

        if acao_menu == 0: #sair da conta
            status = 1
            break

        if acao_menu == 1: #ver saldo
            comando.execute("SELECT saldo FROM BANCO WHERE username = ?", (usuario,))
            saldo = comando.fetchone()[0]
            print(f'Seu saldo: R$ {saldo:.2f}')

        if acao_menu == 2:  #depositar      
            while True:
                deposito = float(input('Quanto você quer depositar?\nR$'))
                if deposito >= 0.0:
                    comando.execute("UPDATE BANCO SET saldo = saldo + ? WHERE username = ?", (deposito, usuario))
                    conexao.commit()
                    break
                else:
                    print('Número inválido.')

        if acao_menu == 3: #sacar
            while True:
                saque = float(input('Quanto você quer sacar?\nR$'))
                comando.execute("SELECT saldo FROM BANCO WHERE username = ?", (usuario,))
                saldo = comando.fetchone()[0]
                if saque >= 0 and saque <= saldo:
                    comando.execute("UPDATE BANCO SET saldo = saldo - ? WHERE username = ?", (saque, usuario))
                    conexao.commit()
                    break
                else:
                    print("Número inválido")
# créditos: joão pedro, um estudante de desenvolvimento de sistemas que programa há 4 dias, ainda estou fazendo gambiarras, não julgue