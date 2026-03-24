#print(len)))
my_list = []

for i in range (1, 10):
    my_list.append(i)
    
print("Original list:", my_list)
print("Lenght of list:", len(my_list))
print()  

y = 0

for x in range (len(my_list)):
    if y == (len(my_list)):
        break
while y < len(my_list):
    if my_list[x] not in my_list[:x]:
        y = y + 1
    else:
        del my_list[x]
        break
        
print("The list with unique elements only.")
print(my_list)