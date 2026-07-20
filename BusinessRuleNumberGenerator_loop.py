# Assignment D: Business Rule Number Generator
# Problem Statement
# You are implementing a Business Rule Engine for number processing.
# Requirements:
# 1.	Generate numbers from 1 to 500 using range().
# 2.	Skip numbers divisible by 6.
# 3.	Stop execution when the first number divisible by 41 is found.
# 4.	Print only odd numbers.
# ________________________________________
# Expected Logic:
# •	Use range(1, 501)
# •	Conditions:
# o	If divisible by 41 → break
# o	If divisible by 6 → continue
# o	If odd → print

for number in range(1, 501):
    if number % 41 == 0:
        break  
    if number % 6 == 0:
        continue  
    if number % 2 != 0:
        print(number, end=" ")