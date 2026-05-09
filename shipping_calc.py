'''
Charlie Olsen
IS 303- A02

Project 2: Shipping Cost Calculator

*Inputs: 
    -Customer Name
    -Weight of parcel (in LBS)
    -Zone parcel is being shipped to

*Process:
    -Validate zone input
    -Validate Validate weight (digit, no negatives, and > 0 lbs)
    -Determine base rate based on weight
    -Determine zone multiplier based on zone input
    -Calculate shipping price (base rate*zone multiplier)

*Output
    -Customer name w/ zone and SHIPPING COST
    -Any Error Message based on bad user inputs

'''
#define zone rate differentials
local_rate = 1.0
regional_rate = 1.5
national_rate = 2.0

#define base rate and weight differntials
base_rate = 12.50
w0_1to5 = 1
w5_1to10 = 1.25
w10_1to20 = 1.5
w20_1to30 = 1.75
w30_1to40 = 2
w40_1to50 = 2.25

#inputs
name = input("Enter Customer Name: ")
weight = input("Enter parcel weight (0.1-50 LBS): ")
zone = input ("Enter Destination Zone (Local (0-99.9 miles), Regional(100-299.9 miles), or National (300+ miles): ").lower()

#validate zone (checks if the user has entered "local", "regional", or "national")
if zone == "local" or zone == "regional" or zone == "national":
    valid_zone = True
else:
    print('Please enter either "Local", "Regional", or "National" as the Zone Input')

#validate weight (check if it's a number and between 0.1 lbs and 50 lbs)
valid_weight = False
if weight.replace(".", "", 1).isdigit():
    valid_weight = True
    floated_weight = float(weight)
    if floated_weight >= 0.1 and floated_weight <= 50.0:
        valid_weight = True
    else:
        valid_weight = False
        print("Weight of parcel cannot be less than 0.1 lbs or greater than 50 lbs")
else:
    print("Please enter the package weight as any number between 0.1 and 50 lbs rounded to the nearest 0.1 lbs")

#determine zone differential rate
if valid_weight == True and valid_zone == True:
    if zone == "local":
        zone_rate = local_rate
    elif zone == "regional":
        zone_rate = regional_rate
    else:
        zone_rate = national_rate
else:
    print("")

#determine weight differential rate
if valid_weight == True and valid_zone == True:
    if floated_weight <= 5:
        weight_rate = w0_1to5
    elif floated_weight <= 10:
        weight_rate = w5_1to10
    elif floated_weight <= 20:
        weight_rate = w10_1to20
    elif floated_weight <= 30:
        weight_rate = w20_1to30
    elif floated_weight <= 40:
        weight_rate = w30_1to40
    else:
        weight_rate = w40_1to50
else:
    print("")

#calculate shipping price
if valid_weight == True and valid_zone == True:
    ship_price = float(base_rate * weight_rate * zone_rate)
    #output customer name, zone, and shipping price
    output_msg = (f"{name}'s {zone} shipping cost is ${ship_price:.2f}!")
    print(output_msg)
else:
    print("Unable to calcluate shipping cost with povided values")



