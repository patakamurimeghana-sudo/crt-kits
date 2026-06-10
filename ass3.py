num = int(input("Enter an integer to reverse: "))
original_num = num
reversed_num = 0

while num > 0:
    digit = num % 10  # Get the last digit
    reversed_num = reversed_num * 10 + digit  # Add the digit to the reversed number
    num = num // 10  # Remove the last digit from the original number

print(f"The reversed integer of {original_num} is: {reversed_num}")