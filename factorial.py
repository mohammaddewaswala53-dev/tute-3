"""// program for factorial"""

num = int(input("enter the number to find the factorial"))
def fact_rec(num):

 if num==0:
         return 1
 else:
         factorial = int(num * fact_rec(num-1))
         return  factorial


print(fact_rec(num))

