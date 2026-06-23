# list=[3,45,32,223,12,43,56,33,78]
# list1=["sum",64,23,56,76,89,5]
# # def print_list(List):
# #     print(len(List))
# #     return 
# # print_list(list)
# # print_list(list1)

# def print_elements(list):
#     for i in list:
#         print(i,end=" ")
        
# print_elements(list)
# print_elements(list1) 

# n=int(input("Enter the value of n = "))

# def cal_fact(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact 
# print(cal_fact(5))

def convertor(usd_val):
    inr_val=usd_val*83
    print(usd_val,"USD = ",inr_val,"INR")
    
    
convertor(5)



def even_odd(n):
    if(n%2==0):
        print("Even")
    else:
        print("Odd")
        
even_odd(7) 


def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)
show(8)               