# write a program to take input from the user for spam detection.

p1  = "make a lot of money"
p2  =  "buy now" 
p3  =  "click this"
p4  =  "subscribe this"
p5  =  "buy this"

message = input("enter your comment")

if (p1 in message  or p2 in message  or p3 in message  or p4 in message  or p5 in message):
    print("this commentis a spam message")

else:
    print("this comment is not a spam message")