import random
num = [1, 2, 3, 4, 5]
lower_alphabets = ['a', 'b', 'c', 'd']
upper_alphabets = ['U', 'X', 'Y', 'Z']
list = num + lower_alphabets + upper_alphabets
print(list)
random.shuffle(list)
print (f"Shuffled combined list: {list}")