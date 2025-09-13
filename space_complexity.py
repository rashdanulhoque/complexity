# Space complexity: θ(1),Auxiliary space =θ(1)
def sum(n):
    return n*(n+1)/2
print(sum(10))
# Linear Space:
def arraysum(a):
   sum=0
   for i in a:
     sum = sum + i

   return(sum)

a = [12, 3, 4, 15]
print(arraysum(a))

# Space Complexity:θ(n),Auxiliary space =θ(1)

def summ(n):
   if(n<=0):
      return 0
   return n+ summ(n-1)
print(sum(10))

