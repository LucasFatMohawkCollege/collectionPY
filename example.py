#initial program    
print("hello world")
while True: 
    try:
        x = int(input("How many numbers would you like printed in hexadecimal code: "))
        break
    except ValueError:
        print("ENTER INTEGER")
   
   
for i in range(1,x+1):
    print(hex(i))
 

#first edit

print("Sebastian Concha - 000976306, was here")