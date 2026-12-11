#Lets learn about for loop in python
#For example, imagine your boyfriend or girlfriend asks you to write I am sorry a 100times, as a developer you can do this in a single line of code uding for loop
#lets do this in python
for i in range(100):
    print("I am sorry")


#After learning that code, 'I am sorry' will be printed 100 times in the output. The for loop iterates over a sequence (in this case, the range of numbers from 0 to 99) and executes the print statement for each iteration.



#Secondly imagine you are a teacher and yoour have scores of 5 students in a list and you want to print each score. You can use a for loop to iterate through the list and print each score.

#lets do it

scores=[10,20,30,40,50,75,34,54,12,87]

for score in scores:
    print(score)
#The code above prints each score of a student
# what if you want to calculate to calculate the total scores

scores=[10,20,30,40,50,75,34,54,12,87]
total=0

for score in scores:
    total+=score

print(total)

#Still we can use the for loop to distinguish the students who passed and failed when combined with if statements
scores=[10,20,30,40,50,75,34,54,12,87]

passed=0

for score in scores:
    if score>=75:
        print(f'{score}, passed')
    else:
        print(f'{score}, failed')
        
