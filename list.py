#numbers = [10, 20, 1, 30, 5, 5]
#biggest_number = 0
#for number in numbers:
 #   if number > biggest_number:
  #      biggest_number = number
#print(biggest_number)

#matrix = [
 #   [1, 2, 3],
  #  [4, 5, 6],
   # [7, 8, 9]
#]
#for row in matrix:
    #for item in row:
        #print(item)
        
        

        
        
numbers1 = [1, 3, 2, 7, 6, 8, 3, 2, 1, 7, 9]
output = []

for number in numbers1:
    if number not in output:
         output.append(number)
         output.sort()
print(output)