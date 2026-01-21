##Pat 1 Creating the Bmi 
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

##BMI calculation :
bmi =  weight / (height ** 2) 
print("Your BMI is : " , round(bmi, 2))


##Part2 writing the function 
def divide_numbers(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."


print(divide_numbers(10, 2))  # Should print 5.0


#part3 making the text file and writing some random data in it.
with open("demo.txt", "w") as file:
    file.write("this is some random data. \n")
    file.write("Python file handling example.")

#step 2 Open file read the contents, and display them 
with open("demo.txt", "r") as file :
    contents = file.read()
    print("File Contents:\n", contents)
    print(contents)

#step3 Add additional text to the existing file(append mode)
with open("demo.txt", "a") as file:
    file.write("\nthis is additional text added to the file.")

#part 4
#dictionary storing products and their prices
products = {
    "apple": 0.99,
    "banana": 0.59,
    "orange": 0.89,
    "milk": 2.49,
    "bread": 1.99,
    "eggs": 3.29
}

print("Available products: ")
for product in products:
    print("-", product)

#accept product name from the user
product_name = input("Enter product name: ").lower()

#check and return the price:
if product_name in products:
    print(f" the price of {product_name} is ${products[product_name]}")
else:
    print(f"Sorry, this product is not available")

#PArt 5
#create an empty list
odd_numbers = list()

#loop through numbers from 1 to 100
for num in range(1, 101):
    #check of the number is odd
    if num%2 != 0:
        odd_numbers.append(num)

#output the odd numbers
print("Odd number from 1 to 100: ")
print(odd_numbers)
