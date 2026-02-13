# convert global variable to local variable 
a=100
def sai():
  b=a
  print(f'{a}:I am from inside the function')

sai()
print(f"{a}:I am from outside the function")
# convert local variable to global variable 

def naveen(a,b):
  c=a+b
  return c
  
sol=naveen(10,20)
print(sol)
