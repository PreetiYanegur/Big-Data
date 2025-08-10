


1. # Print all even numbers in the array.
numbers= [12, 7, 25, 30, 50, 61, 82, 91]
even_numbers=[num for num in numbers if num%2==0]
# even_numbers=list(num for num in numbers if num%2==0)
print("even numbers are" , even_numbers)

2. # Print all odd numbers in the array.
odd_numbers=[num for num in numbers if num%2!=0]
print("odd numbers are" , even_numbers)

3. # Find the sum of all elements in the array.
from functools import reduce
num = [5, 15, 25, 35, 45, 55, 65, 75]
total=sum(num)
print("sum is:", total)
# or
total = reduce(lambda x,y:x+y, num)
print("total is:", total)

4. # Find the maximum and minimum numbers in the array.
numbers= [98, 34, 76, 21, 89, 45, 67, 102]
print("minimum number is: ", min(numbers))
print("maximum number is :", max(numbers))

5. # Count how many positive and negative numbers are in an array.
numbers=[-12, 20, -35, 40, -55, 60, -71, 80]
positive_num=len([num for num in numbers if num>0])
negative_num=len([num for num in numbers if num<0])
print("count of positive numbers are ", positive_num)
print("count of negative numbers are ", negative_num)

#============Conditional & Logical Operations==============================
11. # If a number is divisible by 5, multiply it by 2; otherwise, add 3.
numbers=[10, 15, 18, 22, 35, 40, 50, 55]
print([num*2 if num%5==0 else num+3 for num in numbers])

12. # If a number is greater than 50, reduce it by 10%; otherwise, increase it by 20%.
numbers=[25, 60, 45, 80, 33, 90, 10, 55]
print([num-num*0.1 if num>50 else num+num*0.2 for num in numbers])

13. # Replace all prime numbers in the array with -1.
numbers = [11, 22, 37, 44, 53, 61, 72, 88]
is_prime = lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n**0.5)+1))
print("updated list is: ", [-1 if is_prime(num) else num for num in numbers])

14. # Check if the array forms a palindrome (same forward and backward).
numbers= [1, 2, 3, 4, 3, 2, 1]
if numbers==numbers[::-1]:
    print(numbers, "list is  palindrome")
else:
    print("list is not a palindrome")

15. # Replace all odd numbers with 0 and even numbers with 1.
numbers=[3, 14, 27, 40, 55, 68, 71, 89]
print([1 if num%2==0 else 0 for num in numbers])

# ========Discount & Pricing Related Questions=======
16. # Given an array of product prices, apply a 10% discount on items above 100.
numbers= [150, 200, 50, 80, 120, 95, 300, 400]
print([num-num*0.1 if num> 100 else num for num in numbers])

17. # If a customer buys more than 5 items, apply a 15% discount; otherwise, no discount.
numbers=[120, 40, 60, 80, 100, 30, 50]
total_items=len(numbers)
total_amount=sum(numbers)
print(["Total amount is: ",total_amount-total_amount*0.15 if total_items>5  else total_amount])

18. # If an item price is above 500, give a free item (price 0).
numbers=[250, 500, 750, 300, 100, 800, 900]
print([f"give a free item Rs.0 on {num}" if num>500 else num for num in numbers])

19. # Increase the price of electronics by 5% and groceries by 3%.
items=[("Laptop", 1000), ("Milk", 50), ("Mobile", 500), ("Eggs", 30)]
electronics=[("Laptop"), ("Mobile")]
print([item[1]+item[1]*0.05  if item[0] in items else item[1]+item[1]*0.03 for item in items])

20. # If the total bill is above 1000, apply a flat 100 discount; otherwise, no discount.
numbers=150, 200, 250, 300, 400, 50, 100
total_bill= sum(numbers)
print(["Total bill is : ", num-num-100 if total_bill<1000 else total_bill])




