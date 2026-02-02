#make a dictionary of a customer then use the dictionary to code
#phone_number = {
 #   "0" : "Zero",
  #  "1" : "One",
   # "2" : "Two",
    #"3" : "Three",
    #"4" : "Four",
    #"5" : "Five",
    #"6" : "Six",
    #"7" : "Seven",
    #"8" : "Eight",
    #"9" : "Nine",
#}

#phone = input("Phone_num: ")
#output = ''
#for ch in phone:
 #   output += phone_number.get(ch, "!") + " "
#print(output)


       
    
def emoji_converter(prompt):
    words = prompt.split(" ")
    emoji = {
        ":)" : "😊",
        ":(" : "😔"
}
    output = ""
    for ch in words:
        output = output + emoji.get(ch, ch) + " "
    return output

prompt = input("> ")
print(emoji_converter(prompt))
