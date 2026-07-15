basket1 = {"banana", "apple", "mango", "apple", "grapes"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}
print("The basket 1 =", basket1)
print("The basket 2 =", basket2)

basket1.add("orange")
print("Basket 1 after adding orange =", basket1)

basketintersection = basket1.intersection(basket2)
print("The common fruits in both baskets:", basketintersection)

import array as arr
fruitcount = arr.array('i', [3, 5, 2, 4])
print("The array is =", fruitcount)
fruitcount.insert(0, 1)
print("The array with 1 added to position 1 =", fruitcount)
fruitcount.append(6)
print("The array with 6 added to the last =", fruitcount)
fruitcount.reverse()
print("The reversed version of the array =", fruitcount)

print(" ")
print("*******CLASS FRUIT BASKET ORGANIZER*******")
print("Basket 1 =", basket1)
print("Basket 2 =", basket2)
print("Common fruits =", basketintersection)
print("The fruit counts =", fruitcount)
print("******************************************")