#!/usr/bin/env python3
number=int(input("enter a number less than 25: "))

if (number <= 25):
	for x in range(number,26):
		print(f"inside the loop, my variable is {x}")


else:
	print("Error the number greater than 25.")
