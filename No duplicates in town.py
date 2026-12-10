sd = {
    "id1": {"name": "Sanjay", "class": "V", "subint": "english, math, science"},
    "id2": {"name": "Shomit", "class": "V", "subint": "english, math, science"},
    "id3": {"name": "Rakib", "class": "V", "subint": "english, math, science"},
    "id4": {"name": "Rafiq", "class": "V", "subint": "english, math, science"}
}

result = {}
sk = []

for si, details in sd.items():
    uk = (details["name"], details["class"], details["subint"])
    
    if uk not in sk:
        sk.append(uk)
        result[si] = details
        
for k, v in result.items():
    print(k, ":", v)
    