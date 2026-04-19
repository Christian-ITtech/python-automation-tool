# TO-DO Initialize the authorized variable
path= "C:/Users/Dorge/OneDrive - BYU-Pathway Worldwide/Desktop/Python Projects/3-5-limiting-access-Christian-ITtech/authorized_users.txt"
users = []
fh = open(path, "r")
data = fh.readlines()

for line in data:
    tmp = line.strip().split(",")
    user = {
        "username": tmp[0],
        "password": tmp[1],
        "level": int(tmp[2])
}
    users.append(user)


# TO-DO Prompt user for username/password
user_name = input("Please enter your username: ")
user_password = input("Please enter your password: ")

# TO-DO Compare input username and password with authorized users file
authorized = False
for u in users:
    if u["username"] == user_name and u["password"] == user_password:
        authorized = True
    
# THEN, if authorized is True, run the code from tilling_the_soil.py by copying the necessary code in the BOTTOM 
if authorized:
  

    print('Welcome to the Fertilizer Calculator! I will ask you for the length and width of four rectangular sections. Please enter your measurements in feet (numbers only, please). If you do not have a particular section, simply enter zero (0) for those dimensions! Press ENTER to start!')

    import math
    front_length = float(input("What is the length of the front section? "))
    front_width = float(input("What is the width of the front section? "))

    back_length = float(input("What is the length of the back section? "))
    back_width = float(input("What is the width of the back section? "))

    side1_length = float(input("What is the length of the side1 section? "))
    side1_width = float(input("What is the width of the side1 section? "))

    side2_length = float(input("What is the length of the side2 section? "))
    side2_width = float(input("What is the width of the side2 section? "))
   
    front_area = front_length*front_width
    back_area = back_length*back_width
    side1_area = side1_length*side1_width
    side2_area = side2_length*side2_width
    
    total_area = int(front_area + back_area + side1_area + side2_area)
   
    number_of_bags = math.ceil(total_area/2000)



    
    cost_of_fertilizer = number_of_bags*27

    
    labor_hours = math.ceil(total_area/2500)
    labor_cost = labor_hours*20

    total_cost = cost_of_fertilizer + labor_cost

    nitro = (total_area/2000)*1
    pot = (total_area/2000)*0.125 
    # TO-DO Output the results
    print(f"total area {total_area} sq.feet")
    print(f"Cost of fertilizer: ${cost_of_fertilizer:.2f}")
    print(f"Bags of fertilizer required: {number_of_bags}")
    print(f"Minimum hours required: {labor_hours}")
    print(f"Cost of labor: ${labor_cost:.2f}")
    print(f"Total cost: ${total_cost:.2f}")
    print(f"Nitrogen applied to soil: {nitro:.3f} pounds")
    print(f"Potassium applied to soil: {pot:.3f} pounds")
else:
    print("You have entered invalid credentials, please find your password and start over")
    




