for i in range(1,11):
    print(i)


count = 0

for i in range(1,21):
    if i % 2 != 0:
        count+=1
    
print(count)    

total = 10

while total > 0:
    print(total)
    total -= 1

print("Finished")

user_age = int(input("enter your age: "))

while user_age <= 0:
    user_age = int(input("try again: "))

print(f"Your age is : {user_age}")    