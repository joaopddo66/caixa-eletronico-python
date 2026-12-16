def check_balance(user, cursor):
    cursor.execute("SELECT balance FROM BANK WHERE username = ?", (user,))
    balance = cursor.fetchone()[0]
    return balance

def deposit(user, cursor):
    while True:
        amount = float(input('How much would you like to deposit?\n$'))
        if amount >= 0.0:
            cursor.execute("UPDATE BANK SET balance = balance + ? WHERE username = ?", (amount, user))
            cursor.connection.commit()
            return f"You deposited ${amount}"
        else:
            print('Invalid number.')


def login(cursor):
    login_username = input('Enter your username: ')
    cursor.execute("SELECT username FROM BANK WHERE username = ?", (login_username,))
    result = cursor.fetchone()
    if result is not None:
        login_attempts = 3
        for i in range(3):
            login_password = input('Enter your password: ')
            if login_password != '':
                cursor.execute("SELECT password FROM BANK WHERE username = ? AND password = ?", (login_username, login_password))
                result = cursor.fetchone()
                if result is not None:
                    global user, status
                    status = 2
                    user = login_username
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