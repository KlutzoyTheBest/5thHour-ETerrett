#Name:Ethan Terrett
#Class: 5th Hour
#Assignment: SC4

#You have been transferred to a new team working on a mobile game that allows you to dress up a
#model and rate other models in a "Project Runway" style competition.

#They want to start prototyping the rating system and are asking you to make it.
#This prototype needs to allow the user to input the number of players, let each player rate
#a single model from 1 to 5, and then give the average score of all the ratings.
players = int(input("How many players are there?: "))
added = 0

for i in range(0, players - 1):
    rating = int(input("Rate 1 - 5: "))
    while rating > 5 or rating < 0:
        print("Invalid Rating")
        rating = int(input("Rate 1 - 5: "))
    else:
        added += rating
mean = added / (players - 1)
print(round(mean, 1))