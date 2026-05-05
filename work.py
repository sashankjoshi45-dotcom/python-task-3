1
# first_name = input("Enter your first name: ")
# if first_name == " ":
#     print("invalid first name")
#     is_valid = False
# elif not first_name.isalpha():
#     print("invalid first name")
#     is_valid = False
# else:
#     is_valid = True

# last_name = input("Enter your last name:")
# if last_name == " ":
#     print("invalid last name")
#     is_valid = False
# elif not last_name. isalpha():
#     print("invalid last name")
#     is_valid = False    
# else:
#     is_valid = True

# email = input("Enter your email:")
# if email == " ":
#     print("invalid email")
#     is_valid = False
# elif "@,.com"  in email:
#     print("invalid email")
#     is_valid = False
# else:
#     is_valid = True

# Re_email = input("enter your email again :")
# if email == Re_email:
#     is_valid = True
# else: 
#     print("email doest not match")
#     is_valid = Flase

# password = input("Enter your password:")
# if len(password) >= 6:
#     is_valid = True
    
# else:
#     print("invalid password")

# if is_first_name_valid==True and is_last_name_valid==True and is_email_valid==True and is_re_email_valid==True and is_password_valid==True:
#     print("sign in successful")
# else: 
#     print("sign in failed")


# if is_first_name_valid and is_last_name_valid and is_email_valid and is_re_email_valid and is_password_valid:
#     print("sign in successful")
# else:
#     print("sign in failed")        

2

# age = int(input("Enter your age:"))
# height = int(input("Enter your height in cm:"))
# if age >= 12:
#     print(" you can ride roller coastor")
# elif height >= 140:
#     print(" you cannot ride roller coastor")
# else:
 #     print(" you cannot ride roller coastor")

3

# color = input("enter a color (Red, Yellow, Green):")
# if color.lower() == "red":
#     print("Stop")
# elif color.lower() == "yellow":
#     print("Get Ready")  
# elif color.lower() == "green":
#     print("Go") 
# else: 
#      print("Invalid color. Please enter Red, Yellow, or Green.")   

4

# season = input ("enter a season number(1-4):")
# if season == "1":
#     print("spring")
# elif season == "2":
#     print("summer")
# elif season == "3":
#     print("autumn")
# elif season == "4":  
#     print("winter")
# else:
#     print("invalid season number. Please enter a number between 1 and 4.")

5

# season = input ("enter a season number(1-4):")
# match season:
#     case "1":
#         print("spring")
#     case "2":
#         print("summer")
#     case "3":
#         print("autumn")
#     case "4":  
#         print("winter")
#     case _:
#         print("invalid season number. Please enter a number between 1 and 4.")    

6

# username = input("enter your username:")
# password = input("enter your password:")
# if username == "admin":
#     if password == "admin123":
#         print("login successful")
#     else:
#         print("invalid password")
# else:
#     print("invalid username")    

7

# age = int(input("enter your age:"))
# salary = float(input("enter your salary:"))
# credit_score = int(input("enter your credit score:"))
# if salary >=30000 and credit_score >=700 and 21 <= age <= 60:
#     print("eligible for bank  loan")
# else:
#     if credit_score < 700:
#         print("not eligible for bank loan due to low credit score")
#     elif salary < 30000:
#         print("not eligible for bank loan due to low salary")   
#     elif age < 21 or age > 60:
#         print("not eligible for bank loan due to age")


8

 
# age = int(input("Enter your age: "))
# membership = input("Do you have a membership card? (yes/no): ")
# if age < 12:
#     price = 0
# elif age <= 60:
#     if membership == "yes":
#         price = 150
#     else:
#         price = 200
# else:  
#     price = 100
# print("Your ticket price is Rs.", price)      


9


# salary = float(input("Enter your salary: "))
# years = int(input("Enter your years of service: "))

# if years > 5:
#     bonus = 0.05 * salary
# else:
#     bonus = 0

# print("Your net bonus amount is:", bonus)     
 
10


# radius = float(input("Enter the radius of the circle: "))

# area = 3.14 * radius * radius

# print("Area of the circle is:", area)

11

# age = int(input("Enter age: "))
# gender = input("Enter gender (M/F): ")
# days = int(input("Enter number of days worked: "))

# if age >= 18 and age < 30:
#     if gender == "M":
#         wage = 700 * days
#     elif gender == "F":
#         wage = 750 * days
#     else:
#         print("Invalid gender")
#         wage = 0

# elif age >= 30 and age <= 40:
#     if gender == "M":
#         wage = 800 * days
#     elif gender == "F":
#         wage = 850 * days
#     else:
#         print("Invalid gender")
#         wage = 0

# else:
#     print("Not eligible for work")
#     wage = 0

# print("Total wages:", wage)