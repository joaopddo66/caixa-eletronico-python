import sqlite3
connection = sqlite3.connect("BANK.db")
cursor = connection.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS BANK (
    username TEXT UNIQUE,
    password TEXT,
    balance REAL DEFAULT 0
    )"""
)
connection.commit()
status = 1
username = ''
password = ''
balance = 0.00 
while True:
    while status == 1:
        action = input("What would you like to do?\n1: Create an account\n2: Log in\n3: Shut down\n")

        if action not in ('1', '2', '3'):
            print('Invalid option.')
        if action == '3':
            exit()

        while action == "1":
            username = input("Choose a username: ")
            while username == "":
                print("Invalid username.")
                username = input("Choose a username: ")
            password = input('Choose a password: ')
            while password == "":
                print("Invalid password")
                password = input('Choose a password: ')
            try:
                cursor.execute("INSERT INTO BANK (username, password) VALUES (?, ?)", (username, password))
                connection.commit()
                user = username
                status = 2
                
                break

            except sqlite3.IntegrityError:
                print("That username is already taken.")
                break
    

        if action == "2":
            login_username = input('Enter your username: ')
            cursor.execute("SELECT username FROM BANK WHERE username = ?", (login_username,))
            result = cursor.fetchone()
            if result is not None:
                user = login_username
                login_attempts = 3
                for i in range(3):
                    login_password = input('Enter your password: ')
                    if login_password != '':
                        cursor.execute("SELECT password FROM BANK WHERE username = ? AND password = ?", (login_username, login_password))
                        result = cursor.fetchone()
                        if result is not None:
                            status = 2
                            break
                        else:
                            login_attempts -= 1
                            print(f'Incorrect password. Attempts remaining: {login_attempts}.')
                            if login_attempts == 0:
                                print('Your account has been locked.')
                                exit()
                    else:
                        print("Password cannot be empty.")
                        break
            else:
                print("User not found.")




#menu dentro da conta
    while status == 2:
        print('MAIN MENU') # eu estou imaginando um front-end
        action_menu = int(input('What would you like to do?\n1: Check balance\n2: Deposit\n3: Withdraw\n0: Log out\n'))

        if action_menu == 0: #sair da conta
            status = 1
            break

        if action_menu == 2:  #depositar      
            while True:
                amount = float(input('How much would you like to deposit?\nR$'))
                if amount >= 0.0:
                    cursor.execute("UPDATE BANK SET balance = balance + ? WHERE username = ?", (amount, user))
                    connection.commit()
                    break
                else:
                    print('Invalid number.')

        if action_menu == 3: #sacar
            while True:
                withdraw = float(input('How much would you like to withdraw?\nR$'))
                cursor.execute("SELECT balance FROM BANK WHERE username = ?", (user,))
                balance = cursor.fetchone()[0]
                if withdraw >= 0 and withdraw <= balance:
                    cursor.execute("UPDATE BANK SET balance = balance - ? WHERE username = ?", (withdraw, user))
                    connection.commit()
                    break
                else:
                    print("Invalid number")