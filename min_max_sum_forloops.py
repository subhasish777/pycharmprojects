#total of a list

scores=[24,53,13,67,67,89,98,76,5,4,103]

print(f"total number of players {len(scores)}")
'''
#find sum 
total =0
highest = scores[0]
for score in scores:
    total=total+score
    if highest < score:
        highest = score
print("Highest score is", highest)
print("The total score is" ,total) #total
'''
#alternate method sum and highest
total = sum(scores)
highest = max(scores)

print("Highest score is", highest)
print("The total score is" ,total) #total




