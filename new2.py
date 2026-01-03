'''
i=0
while i < 4:
    i += 1
    
    
else: #Execused because no break in for
    print("No Break")
    
i = 0
while i < 4:
    i += 1
    break
else:  
    print("No break")
'''
i=0   
while i <10:
        i+=1
        if i % 2 == 0:
            continue # skip even number 
        
        print(i)
        