#the function to calculate height of ball
def calculate_height(h0, t):
 g=9.8
 return h0-0.5*g*t*t

#get input of height and time from used at 3 different time intervalls
h0=float(input("enter initial height"))
time=float(input("enter time"))
print(f"the height of the ball at {time} seconds is {calculate_height(h0, time)}")
       
h0=float(input("enter initial height"))
time=float(input("enter time"))
print(f"the height of the ball at {time} seconds is {calculate_height(h0, time)}")
       
h0=float(input("enter initial height"))
time=float(input("enter time"))
print(f"the height of the ball at {time} seconds is {calculate_height(h0, time)}")
       


#the function to calculate the distance travelled of car
def calculate_car_distance(t):
 speed=20
 return speed*t
 
#get input from user 3 times 
time=float(input("enter time"))
print(f"the car will travel{calculate_car_distance(time)} in {time}")

time=float(input("enter time"))
print(f"the car will travel{calculate_car_distance(time)} in {time}")

time=float(input("enter time"))
print(f"the car will travel{calculate_car_distance(time)} in {time}")
