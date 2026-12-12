name = str(input('Enter your name: '))
while name == "":
    print('Please enter your name and should be a valid name')
    name = str(input('Enter your name: '))

password = input('Create your password: ')
while password == "":
    print('Please create your password')
    password = input('Create your password: ')

#Confirming password
confirm_password = input('Confirm your password: ')
while confirm_password != password:
    print('Password did not match. Please re-enter your password')
    confirm_password= input('Confirm your password: ')

print(f'Dear {name} your account was successfully created👏🍾')
