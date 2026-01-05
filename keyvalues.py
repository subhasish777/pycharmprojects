#keys cannot be list , sets , dictionary
#allowed keys - str , int , float, boolean , tuple

#values can be any data type


d1= {
    "id": 4821, "name": "Orion", "scores": [87, 45, 92, 66], "tags": ["cloud", "python", "automation"],
    "active": True, "balance": 1537.42, "preferences": {"theme": "dark", "languages": ["English", "Spanish", "German"],
        "notifications": False}, "misc": ["X9", None, 2025, "alpha"]
}

#print the keys only
print(d1.keys())

#print the values
print(d1.values())
#print items

print(d1.items())