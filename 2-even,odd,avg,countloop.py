# Take 20 numbers and print
# even numbers,
# odd numbers,
# sum of even numbers,
# sum of odd numbers,
# average of even numbers,
# average of odd numbers,
# count of even and odd numbers,
# total sum of even and odd numbers,
# total average of even and odd numbers,
# total count of even and odd numbers.

even_sum = 0
odd_sum = 0
even_count = 0
odd_count = 0

for i in range(1,21):
    if i % 2 == 0:
        print(f"{i} is even")
        even_sum = even_sum + i
        even_count = even_count + 1
    else:
        print(f"{i} is odd")
        odd_sum = odd_sum + i
        odd_count = odd_count + 1

even_avg = even_sum / even_count
odd_avg = odd_sum / odd_count
total_sum = even_sum + odd_sum
total_count = even_count + odd_count
total_avg = total_sum / total_count
even_numbers = [i for i in range(1, 21) if i % 2 == 0]
odd_numbers = [i for i in range(1, 21) if i % 2 != 0]

print(f"Sum of even numbers: {even_sum}")
print(f"Sum of odd numbers: {odd_sum}")
print(f"Average of even numbers: {even_avg}")
print(f"Average of odd numbers: {odd_avg}")
print(f"Count of even numbers: {even_count}")
print(f"Count of odd numbers: {odd_count}")
print(f"Total sum: {total_sum}")
print(f"Total count: {total_count}")
print(f"Total average: {total_avg}")
print(f"Even numbers: {even_numbers}")
print(f"Odd numbers: {odd_numbers}")
