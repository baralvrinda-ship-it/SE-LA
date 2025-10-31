'''
1)
for n = 3
  *
 ***
*****
'''

n = int(input("Enter the nnumber:"))

for i in range(1, n+1):
    print(" "* (n-i), end="")
    print("*"* (2*i-1), end="") # end="" it will not give bydefalut new line
    print("") # not print("\n") it will give 2 new line
'''
2)
for n = 3
*
**
***
'''
n = int(input("Enter the nnumber:"))

for i in range(1, n+1):
    print("*"* (i), end="")
    print("")
    

'''
3)
* * *
*   * 
* * *
'''

n = int(input("Enter the nnumber:"))

for i in range(1,n+1):
    if(i==1 or i == n):
        print("*"* n)
    else:
       print("*" + " "* (n-2) + "*")

'''
4)
***
**
*
'''
n = int(input("Enter the nnumber:"))
def pattern(n):
    if(n==0):
        return
    print("*" * n)
    pattern(n-1)

pattern(n)
