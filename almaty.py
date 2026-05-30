
def welcome (a,b):
    found=False
    
    for i in a:
        if i==b:
            found=True

    if found:
        x=[i * b for i in a]
        print(x)
    else:
        print('not found') 
        
welcome([12, 32, 55, 12, 100, 23, 556], 3)


# чтобы каждый раз не повторялась "not found" при проверки значения b в a
def welcome (a,b):

    if b in a:
        x=[i * b for i in a]
        print(x)
    else:
        print('not found') 
        
welcome([12, 32, 55, 12, 100, 23, 556], 3)

