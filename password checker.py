import random
def passwordCreator(length):
    password = ''


    for i in range(int(length)):
        randomnum = random.randint(0,2)
        if randomnum == 0:
            password += random.choice(letters)
        elif randomnum == 1:
            password += random.choice(numbers)
        elif randomnum == 2:
            password += random.choice(specials)

    return password

password = input("Please input your password: ")
letters = 'qwertyuiopasdfghjklzxcvbnm'
numbers = '1234567890'
specials = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/~`"
count = 0
lines = ['123456', '123456789', '12345678', 'password', 'qwerty123', 'qwerty1', '111111', '12345', 'secret', '123123', '1234567890', '1234567', '000000', 'qwerty', 'abc123', 'password1', 'iloveyou', '11111111', 'dragon', 'monkey', 'Sources']
checklist = {
    "too short" : None,
    "only characters/numbers": None,
    "common words": None,
    'no special letters': None,
    "Not unique": None
}

if len(password) < 8:
    print("Password is too short.")
    count += 1
    print(f"The count is now {count}")
    checklist['too short'] = True
else:
    checklist['too short'] = False

if password.isalpha() or password.isdigit():
    print("Password either consists of only characters or only numbers.")
    count += 1
    print(f"The count is now {count}")
    checklist['only characters/numbers'] = True
else:
    checklist['only characters/numbers'] = False

for line in lines:
    if line in password:
        checklist["common words"] = True
        count += 1
        print("Password has a common word.")
        print(f"The count is now {count}")
    else:
        checklist['common words'] = False

if not any(special in specials for special in password):
    checklist["no special letters"] = True
    count += 1
    print("No special characters.")
    print(f"The count is now {count}")


if password == password.lower():
    print("this password is only lowercase, therefore not unique.")
    count += 1
    checklist['Not unique'] = True
    print(f"The count is now {count}")
if password == password.upper():
    print("this password is only upper case, therefore not unique.")
    checklist['Not unique'] = True
    count += 1
    print(f"The count is now {count}")

if count >= 4:
    checklist['Guessable'] = True
    print("Your password is guessable.")

improvement = input("Would you like a new improved password? Y/N: ")
if improvement.lower() == 'y':
    while True:
        length = input("Please input a number greater than 8: ")
        if not length.isdigit():
            print("only numbers please.")
        elif int(length) <= 8:
            print("greater than 8 please!")
        else:
            break
    newpass = passwordCreator(length)
    print(f"Your new password is {newpass}")