

#name = len(input('name: '))
#if name is < 3 cha long print name must be at least 3 character
#if name < 3:
 #   print("name must be at least 3 characters!")
#otherwise if it's more tham 50 char long print name can be a maximum of 50 cha
#elif name > 50:
 #   print("name can be a maximum of 50 characters!")
#otherwise name looks good
#else:
 #   print("name looks good!")
 
 
#weight = int(input("Weight: ").upper())
#unit = input("(L)b(s or (K)g: ").upper()
 #unit in pounds convert to kg
#if unit == 'L':
 #   kg =weight * 0.454
  #  print(f' you are {kg} in kilograms ')
#elif unit == "K":
 #  lbs = weight / 0.454
  # print(f' you are {lbs} in pounds')
  
#import random
#guess = ""
#secret_number = random.randint(1, 5)
#guess_count = 0
#guess_limit = 5
#print("Rule: make a guess from the number 1 ----> 10... you can only make 5 guesses!")

#while guess_count <guess_limit:
 #   guess = int(input(' Guess: '))
  #  guess_count += 1
   # if guess == secret_number:
    #    print("You win!")
     #   break
#else:
#    print("You lose! ")

#command = ""
#on = False
#while True:
 #   command = (input("> ")).lower()
#if we type help we get some command 
  #  if command == 'help':
   #     print('''
#start - to start the car
#stop - to stop the car
#quit - to ext             
#''')
# start to start
 #   elif command == "start":
  #      if on:
     #       print("car already start")
      #  else:
       ##    print("Car started....Ready to go!")
# stop to stop        
   ##    if not on :
     ###     on = False
        #    print("car  stopped")
#quit to exit
    #elif command == 'quit':
     #   break
#any other word our programme tells us that they don't understand that
    #else:
     #   print("I don't understand that...")

#prices = [10, 20, 30]
#total_price = 0


#for price in prices:
 #   total_price += price
    

#print(total_price)

numbers = [5, 2, 5, 2, 2]
for ch in numbers:
  output = ''
  for item in range(ch):
    output += "x"
  print(output)