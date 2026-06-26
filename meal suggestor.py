
import random
morning = [ "omelets" , " sandwhich" , " bread butter" , "poha" , "upma" , "coffee" , "tea"]
afternoon  = ["rice , dal" , "roti sabzi" , "rajma chawal"]
evening = ["maggi" , "tea" , "coffee" , "alloo bhujia" , "sandwhich" , "samosa" , "fruits"]
night = ["roti , sabzi" , "rice , dal ,sabzi" , "khicdi" , "curd rice " , "rajma chawal " , ]
time = input("choose(morning , afternoon , evening , night) : ").lower()
if  time == "morning" :
    food = random.choice(morning)
    print(food)
elif time == "afternoon":
    food = random.choice(afternoon)
    print(food)
elif time == "evening":
    food = random.choice(evening)
    print(food)
elif time == "night":
    food = random.choice(night)
    print(food)
else:
    print("u crazy rn bro?")
