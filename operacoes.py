import sqlite3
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
        while login_attempts > 0:
            login_password = input('Enter your password: ')
            if login_password == '':
                print("Password cannot be empty.")
                continue
            else:
                cursor.execute("SELECT password FROM BANK WHERE username = ? AND password = ?", (login_username, login_password))
                result = cursor.fetchone()
                if result is not None:
                    return 2, login_username
                else:
                    login_attempts -= 1
                    print(f'Incorrect password. Attempts remaining: {login_attempts}.')
                    if login_attempts == 0:
                        print('Your account has been locked.')
                        exit()
    else:
        print("User not found.")
        return 1, None

    return 1, None

def create_account(cursor):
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
        cursor.connection.commit()
        return 2, username

    except sqlite3.IntegrityError:
        print("That username is already taken.")
        return 1, None