n = int(input("Enter a number: "))

for i in range(n):  # loop for row
    for j in range(1,n+1): #loop for column
        print(j,  end="")
    print()