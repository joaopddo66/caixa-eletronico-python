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
            break
        else:
            print('Invalid number.')