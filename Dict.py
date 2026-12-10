td = {"Codingal": 2, "is": 2, "best": 2, "for": 2, "coding": 1}

print("Original dictionary: " + str(td))

K = 2

res = 0
for key in td:
    if td[key] == K:
        res = res + 1
        
print("Frequency of K is: ", str(res))