import time 
hour=(time.strftime("%H"))
hour=int(time.strftime("%H"))

if(hour >= 0 and hour <12 ):
    print("Good Morning Sir ")
elif(hour >=12 and hour <17):
    print("Good Afternoon Sir ")
elif(hour >=17 and hour <=20):
    print("Good Evening Sir ")
else: # 20 to 23
    print("Good Night Sir ")
