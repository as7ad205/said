
goal=input("what is your goal? ")
file=open("goal.txt","w")
file.write(goal+"\n")
file.close()

print("your goals for today are:",goal)
