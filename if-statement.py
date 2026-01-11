#         conditional statements {if elif and else}


#ex.1 to ask the user to input their age and find that whether they are elligible to vote or not

a=int(input("enter your age:"))
if(a>=18):
       print("you are elligible to encounter your vote")
else:
  print("you are not ellligible to encounter your vote")    
  
  
  
  
    
  
 # ex.2 to find the greatest numbers from the input entered by the user
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=int(input("enter the third number:"))
d=int(input("enter the last number:"))
if(a>b and a>c and a>d):
       print(a,"is the greatest among the given numbers.")
elif(b>a and b>c and b>d)       :
       print(b,"isthe greatest number among the given ones.")
elif(c>a and c>b and c>d):
       print(c,"is the greatest among the given numbers.")
else:
       print(d,"is the greatest number among the given numbers.")
       
       
       
       
       
       
       
#ex.3 to take the marks input from the user and calculated whether thry fail or pass
science=int(input("enter the marks of science:"))
math=int(input("enter the marks scored in math:"))
physics=int(input("enter the marks scored in physics:"))
totalmarks= (science+physics+math)
if(totalmarks>=120 and science>=30 and math>=30 and physics>=30):
       print("you got passsed.")
else:
       print("you got failed.")
       
       
       
       
       
       
#ex.4 write a program that detects the scam message containing the key word like ("make a lot of money ,buy now,suscribe this ,click this")
message=input("enter the message which u want to check:")
m1="make alot of money"
m2="suscribe this"
m3="click this"
m4="buy now"
if(m1 in message or m2 in message or m3 in message or m4 in message):
       print("Alert!!!!!!this might be a scam message please be careful as it contains the words using probably in a scam messages!!!!",message)
else:
       print("this is not a scam message.")

"""here in key wortds is used to check whether the given word or (elements)) exist in the given string(list/sets/tuple) or not we can use the on in set list or tuple
       """
       
       
#5.to check wheteher the given username contains at leat 10 characters or not
name_1=input("enter your name:")
len_1=len(name_1)
if(len_1<=10):
       print("the given username contains less than 10 characters in it!!")
else:
       print("the given username doesn't contains less than 10 characters")
       
       
#6.to create a lsit containing the person's name in it and check whether the list contain the name input by the user or not
user_name=["harry","shyam","geeta","shourab","arpit","ganesh","joy"]
name=input("enter the name whcich u want to check or not:")
if(name in user_name):
       print("yes the name is given in the lsit.")
else:
       print("Error !!! name not found in the given list")
       
#7.to calculate the division using the user given percentage
per=int(input("enter your percentage here:"))
if(per>=40):
       if(per>=60 and per>=80):
              if(per>=80):
               print(" Congrats!!!you got distinction")
              else:
                 print("Good one!! you got first division ")
                 
       else:
              print("you got second divison.")
else:
 print("Congratulations u have succesfully wasted ur parent's money.")


#8. to check whether the given post is talking about a particular person or not
key_word="Saurav"
post=""""Hi, I’m Saurav 
I’m someone who enjoys learning new things and improving myself every day.
Interested in technology, problem-solving, and exploring new ideas.
Always moving forward, one step at a time. """
if(key_word in post):
       print("the post is talikng about you \n mr.saurav.")
else:
       print("sorry to say but the given post is not about you \n mr.saurav.")
       