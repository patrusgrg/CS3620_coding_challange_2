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
with open("demo.txt","" r") as file :
    contents = file.read()
    print("File Contents:\n", contents)