import random
# project to sim the board game: "W.W.B" with the goal of, seeing how many turns it takes to get to the end of the game (100 spaces)
# by: Christopher Kennedy 1-17-26



def secondRoll():
    pass



# vars of game mechincs 
steps = 0  #How many spaces were moved in total 
total_roll = 0 #total dice rolls
reset = 0 #game restart from failing to get a 5 on the second dice roll
turns = 0 # counter for every successful dice roll
boardPos = 0 # position on board, when at 100 the game is won!


print(" Welcome to my simulation of WWB")
print("Type yes to play or no, if you want too.")

gameStart = input("Please type in yes: ")

while gameStart == ('yes'):
    print("The first die has been tossed!:")
    for roll in range(0,6):
        print(roll)
        total_roll += 1
        print("the total roll is:" ,total_roll)
        if roll == 5:
            print("You landed on 5! How fun,but you'll have to roll another 5 on the second die, or else...")
            
                
            
      
        
        
        
    
    
    
    
    


