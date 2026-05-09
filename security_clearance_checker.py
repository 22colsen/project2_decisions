'''
Charlie Olsen
IS 303- A02

*Inputs:
-Clearance Level (Admin, Employee, or Visitor)
-Time of day (0000-2400 format)

*Process
-Validate Clearance Level
    admin = "You may enter 24/7/365"
    employee = "You may enter from 0600 to 2000"
    visitor = "Visiting hours are 1200 to 1400"
-Validate Time

*Output:
-As a {clearance level} you (are/aren't) permited to enter at {time}
'''
#define variable
admin = "You may enter 24/7/365"
employee = "You may enter from 0600 to 2000"
visitor = "Visiting hours are 1200 to 1400"

#inputs
level = input("Select Your Clearance Level (Admin, Employee, or Visitor)" ).lower()
hour = input("What is the hour (do not include minutes) using the 0000-2400 format. EX: If the time is 18:47, please type 18. ")
minutes = input("What is the minute (do not include the hour) using the 0000-2400 format. EX: If the time is 18:47, please type 47. ")

#process

#validate level
valid_level = False
if level == "admin" or level == "employee" or level == "visitor":
    valid_level = True
else:
    print('Please ensure you entered one of the following "Admin", "Employee", or "Visitor"')

#validate hour
valid_hour = False
if hour.isdigit():
    int_hour = int(hour)
    if int_hour >= 0:
        if int_hour <= 24:
           valid_hour = True 
        else:print("Please type a proper hour value (between 0-24) (whole numbers only) ")
    else:print("Please type a proper hour value (between 0-24) (whole numbers only) ")
else:
    print("Please type a proper hour value (between 0-24) (whole numbers only) ")

#Validate minutes
valid_minutes = False
if minutes.isdigit:
    int_mins = int(minutes)
    if int_mins >= 0:
        if int_mins <=60:
            valid_minutes = True
        else:
            print("Please enter a valid minutes value between 0-60 (whole number only)")
    else:
        print("Please enter a valid minutes value between 0-60 (whole number only)")
else:
    print("Please enter a valid minutes value between 0-60 (whole number only)")

#Process Clearance Permissions
clearance = False
if valid_hour == True and valid_level == True and valid_minutes == True:
    if level == "admin":
        clearance = True
    elif level == "employee":
        if int_hour >= 6:
            if int_hour <= 19:
                clearance = True
                
            else: 
                print(f"You may not enter at the current time.{employee}")
        else: 
            print(f"You may not enter at the current time.{employee}")
    elif level == "visitor":
        if int_hour >= 12:
            if int_hour <= 13:
                clearance = True
            else: 
                print(f"You may not enter at the current time.{visitor}")
        else: 
            print(f"You may not enter at the current time.{visitor}")
    else:
        print ("Congrats, you have hacked the system")
else:
    print("Fix inputs before continuing")

#outputs
if valid_hour == True and valid_level == True and valid_minutes == True:
    if clearance == True:
        print("You may enter!")
    else:
        print("Access Denied")
else:
    print("")