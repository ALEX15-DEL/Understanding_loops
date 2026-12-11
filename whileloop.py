#Lets go througha while loop
#A while loop repeats code as long as condition is true
#example

number=1
while number<=10:
    print(number)
    number+=1
#The above code will output the numbers from 1 to 10 in ascendind order

#Lets create a real example of a login page
# Ask for the name and remove extra spaces
name = input("Enter your name: ").strip()

# Repeat if the name is empty OR if it contains digits/symbols instead of letters
while name == "" or not name.isalpha():
    print("Invalid input. Please enter a valid name using letters only.")
    name = input("Enter your name: ").strip()

print(f"Welcome, {name}!")
