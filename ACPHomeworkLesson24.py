# THE STORY OF THE ACP WAS NOT SEEN SO I DID 
# BASED ON THE DESCRIPTION OF THE ACP


snack1 = {"orange", "apple", "mango", "apple", "grapes"}
snack2 = {"mango", "kiwi", "banana", "kiwi"}
print("The snack box 1 =", snack1)
print("The snack box 2 =", snack2)

snack1.add("banana")
print("Snack box 1 after adding banana =", snack1)

snackscommonvalues = snack1.intersection(snack2)
print("The common fruits in both snack boxes:", snackscommonvalues)

import array as arr
snackcounts = arr.array('i', [4, 6, 4, 5])
count4 = snackcounts.count(4)
print("The count of 4 in the snacks array =", count4)
count6 = snackcounts.count(6)
print("The count of 6 in the snacks array =", count6)
count3 = snackcounts.count(3)
print("The count of 3 in the snacks array =", count3)
count5 = snackcounts.count(5)
print("The count of 5 in the snacks array =", count5)

print("*******CLASS SNACK BOX ORGANIZER*******")
print("Snack Box 1 =", snack1)
print("Snack Box 2 =", snack2)
print("Common snacks =", snackscommonvalues)
print("The snack counts =", snackcounts)
print("******************************************")