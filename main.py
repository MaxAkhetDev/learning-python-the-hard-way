def fib_tab (n):
    t =[]
    for i in range (n+1):
        if i == 0:
            t.append(0)
        elif i == 1:
            t.append(1)
        else:
            t.append(t[i-1]+t[i-2])
        
    return t

print(fib_tab(10))

