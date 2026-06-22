list1=[1,2,1]

input("Enter the list to check 1 ")
copy_list1=list1.copy()
copy_list1.reverse()
if(copy_list1==list1):
    print("palindrome")
else:
    print("not palindrome")
