from operacoes import deposit, check_balance, login, create_account
import sqlite3
connection = sqlite3.connect("BANK.db")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS BANK (
    username TEXT UNIQUE,
    password TEXT,
    balance REAL DEFAULT 0,
    blocked INTEGER DEFAULT 0
    )"""
)
connection.commit()
status = 1
balance = 0.00 
while True:
    while status == 1:
        action = input("What would you like to do?\n1: Create an account\n2: Log in\n3: Shut down\n")

        if action not in ('1', '2', '3'):
            print('Invalid option.')
        if action == '3':
            exit()
        if action == "1":
            status, user = create_account(cursor)
        if action == "2":
            status, user = login(cursor)




#menu dentro da conta
    while status == 2:
        print('MAIN MENU') # eu estou imaginando um front-end
        action_menu = int(input('What would you like to do?\n1: Check balance\n2: Deposit\n3: Withdraw\n0: Log out\n'))

        if action_menu == 0: #sair da conta
            status = 1
            break

        if action_menu == 1:
            print('Balance: $', check_balance(user, cursor))

        if action_menu == 2:
            print(deposit(user, cursor))

        if action_menu == 3: #sacar
            balance = check_balance(user, cursor)
            while True:
                withdraw = float(input('How much would you like to withdraw?\nR$'))
                if withdraw >= 0 and withdraw <= balance:
                    cursor.execute("UPDATE BANK SET balance = balance - ? WHERE username = ?", (withdraw, user))
                    connection.commit()
                    break
                else:
                    print("Invalid number")
