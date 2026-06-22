# def cal_sum(a,b):
#     # a=int(input("Enter the value of a="))
#     # b=int(input("Enter the valuer of b="))
#     sum=a+b
#     return sum
# print(cal_sum(6,8))

def avg_three(a,b,c):
    avg=(a+b+c)/3
    return avg
ans=avg_three(2,3,4)
print(ans)
print(avg_three(2,3,4))

def greet(name):
    print("Hi",name)

greet("Abhishek")  
#positional argument
def Greet(name,city):
    print(f"Welcome {name} to {city}")
    
Greet("Abhishek","Mumbai")

#keyword argument
def Greet1(name,city):
    print(f"Welcome {name} to {city}")
    
Greet1(name="Abhishek",city="Mumbai")
#default argument
def Greet1(name="Xyz",city="abc"):
    print(f"Welcome {name} to {city}")
    
Greet1(name="Abhishek",city="Mumbai")

#use of return statement

def get_full_name(first_name,last_name):
    full_name=f"{first_name} {last_name}"
    return full_name
name=get_full_name("Abhishek","Sinha")
print(name)
      
#decorator in functions
#main function >function add
#without changing the main function code

def my_decorator(func):
    def Wrapper():
        print("Something is happening before the function is called")
        func()
        print("Somenthing is happening after the function is called")
    return Wrapper

@my_decorator
def say_hello():
    print("Hello")
    
say_hello()    

#yield keyword
def count_down(num):
    while num>0:
        yield num #returns values at a time
        num-=1

#using the generator
for number in count_down(5):
    print(number)
    
    
# lambda argument:expression condition

add_Ten=lambda x:x+10
print(add_Ten(5))       

         
        