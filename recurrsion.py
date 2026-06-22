# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1)
# show(8)        
  
  
# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     return n*fact(n-1)

# print(fact(5))        


# def cal_sum(n):
#     if(n==0):
#         return 0
#     return n+cal_sum(n-1)
# print(cal_sum(10))

def print_list(list,idx):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)
    
name=["skef","fw","fefef",3553]
print_list(name,0)