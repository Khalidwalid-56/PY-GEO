print("khaled")
print("9" *8)

print("*************************************")

name = "khaled"
print(name)
print("NAME =" + name)

print("*************************************")

num = 7
function_num=6.3
print(num)
print(function_num)
is_boolean= True or False
print(is_boolean)
    

print("*************************************")


#name= input("whate is your name?")
#print("My name is " + name)


print("*************************************")


#banana_input = input("how many bananas did you take?")
#num_banana=8 - int (banana_input)
#print("Number of bananas now is " +  str(num_banana))



print("*************************************")

message= '''hello
il love you
asmaaa
'''
print(message)
first_name= "khaled"
last_name= "waled"
msg= f'My first name is  {first_name}  and my last name is  {last_name}'

print(msg)


print("*************************************")

name= "Python program"
print(len(name))

print(name[8])

print(name[7:])
print(name[-4])
print(name.lower)
print(name.replace("thon","air"))



print("*************************************")


num=10
num2=4

print(num // num2)
print(num % num2)
print(num ** num2)


res= 5*2+3**2

print(res)


print(round(2.9))
print(abs(-2.5))


print("*************************************")


import math
print(math.gamma)


print("****************IF/ELSE****************")



is_student= False
is_grad= True

if is_student:
    print("welcom to the school")
elif is_grad:
    print("congrats")
else:
    print("you can't come inside")


print("*************************************")


is_man=True
is_engeneer=False

if is_man and is_engeneer:
    print("DATA SCIENTEST")
else:
    print("NOT man")


is_man=True
is_engeneer=False

if is_man or is_engeneer:
    print("DATA SCIENTEST")
else:
    print("NOT man")


is_man=True
is_engeneer=False
     
if is_man and not is_engeneer:
    print("DATA SCIENTEST")
else:
    print("NOT man")


print("*************************************")


is_degree=40
if is_degree==50:
    print("you got full degree")

elif is_degree >= 30:
    print("you did well")

elif is_degree < 30:
    print("exam pass")
    

print("exame ended")


print("**************LOOPS**************")


counter =1
while counter <=5:
    print(counter)
    counter+=1

print("******************")
name= "asmaa"
for i in name:
    print(i)

print("******************")

for i in range(1,20,2):
    print(i)

print("******************")

for num1 in range(2):
        for num2 in range(2): 
            print(f'{num1},{num2}')

print("******************")

#name = "asmaa"
#count=0

#while count <2:
 #   guess_name = input ("please guess the name!")
  #  count += 1
   # if name == guess_name:
    #    print("you are correct")
     #   break
    #else:  
     #   print("try again")
        
        
print("******************")

msg = "OH Good Morning Python"
res =''

for i in msg:
    if i.lower() == "o":
        i = "5"
    res += i

print(res)


print("*************************************")

def loving (fi_name, la_name):
   return print(f'i love {fi_name},{la_name}')

loving("Asmaa","Mohamed")


print("******************")

#this function return even/odd
def is_even(num):
    if (num % 2 == 0):
        return print("even")
    return print("odd")

is_even(5)

#this function return number 0 or 1
def is_return(num):
    return print(f'{num % 2}')

is_return(4)

print("******************")

def grade_percent (mygrade, full_marck):
    return mygrade / full_marck * 100

mygrade =grade_percent (64, 80)
print (f'the grade is {mygrade} %')



print("*******************OOP*****************")

class colour():
    def black (self):
        print("black")
    def red (self):
        print("red")

colour = colour()
colour.black
colour.red



class circle():
    def __init__(self,r):
          self.r =r
          
        
    def diameter(self):
        d = 2 * self.r
        print(f'diameter equales {d}')
   
circle =circle (7)
circle.diameter()

        
print("*******************OOP*****************")


class animale():
    def move(self):
        print("walk")
    def sound(self):
        pass

class dog(animale):
    def sound(self):
        print("grak")

class snack():
    def move(self):
        print("crawl")
dog= dog()
snack=snack()

dog.move()
dog.sound()
snack.move()

print("*******************OOP*****************")


from name import my_love


my_love("ASMAA")

print("*******************OOP*****************")

class student ():
    def __init__(self ,name , age):
        self.n =name
        self.a =age

student =student (" asmaa ", 20)

print(f'the name is {student.n} and the age is {student.a}')

print("*******************OOP*****************")

