#PART A LOOPS:
# P 1 num from 1-10
for i in range(11):
    print(i)
    
    
# P2 even num

for y in range (22):
  if y%2==0:
     print (y)

#p3 string python al chaaacters
text = "Python"
  
print(text[0])
print(text[1])
print(text[2])
print(text[3])
print(text[4])
print(text[5])

#p4 5-1
i = 5
while i > 0:
    print(i)
    i -= 1
#p5 1-5 while loop
i = 1
while i<6:
   print (i)
   i +=1




#PART B FUNCTIONS
#P6
def hello_python():
      print ("Hello python")

hello_python()

# P7
def print_number(num):
    print(num)

print_number(42)

#P8
def print_sum(a, b):
    print(a + b)

print_sum(3, 5)  
#P9
def check_even_odd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")


check_even_odd(4) 
#P 10
def print_1_to_5():
    for i in range(1, 6):
        print(i)

# Call it
print_1_to_5()


#PART C MINI PROJECT
def print_table(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

 
print_table(6)
