number_input = int(input("enter positive integer: "))

while number_input <= 0:
    number_input = int(input("invalide number try again: "))
total = 0
even_count = 0

for i in range(1, number_input + 1):
    total += i
    if i % 2 == 0:
        even_count += 1
avarage = total/number_input

print(f"total: {total}")
print(f"even_count: {even_count}")
print(f"average: {avarage:.2f} ")

    
