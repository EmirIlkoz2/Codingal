countrycode = {"india" : "0091",
               "australia" : "0025",
               "nepal" : "00977"}
print("Country code for India:")
print(countrycode.get("india", "It is not found"))
print("Country code for Japan:")
print(countrycode.get("japan", "It is not found"))