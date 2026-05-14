#Take user input
a = str(input("Enter a word: ")).upper()
print(a)

#program to check break keyword
for i in a:   #iterate for loop
    if (i == 'A'):   #condition 1
        
        #display result
        print("A is found")
        break   #break statement
        
else:
    
    #display result
    print("A not found")