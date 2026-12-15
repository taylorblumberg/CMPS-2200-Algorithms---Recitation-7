def fib_recursive(n, counts): #completed
    """
    Return the nth Fibonacci number. 
    counts is a list of n+1 elements, where counts[i] is incremented
    each time fib_recursive(i, counts) is called.
    """    
    counts[n] += 1
    #base case
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_recursive(n-1, counts) + fib_recursive(n-2, counts)
    
def fib_top_down(n, fibs): #completed
    if fibs[n] != -1:
        print("accessed data from fibs_list")
        return fibs[n]
    if n == 0:
        #fibs[0] = 0
        return 0
    elif n == 1:
        #fibs[1] = 1
        return 1
    else:
        #print("recursively calling n-1)")
        num1 = fib_top_down(n-1, fibs)
        #print("recursively calling n-2)")
        num2 = fib_top_down(n-2, fibs)
        #print("setting fibs[n]")
        fibs[n] = num1 + num2

    #print("returned fibs[n]")
    return fibs[n]

def fib_bottom_up(n): #completed
    save_list = [0]*(n+1)
    save_list[1] = 1
    for i in range(n+1):
        if i == 0:
            continue
        if i == 1:
            continue
        save_list[i] = save_list[i-1] + save_list[i-2]

    return save_list[-1]


"""
counts_list = [0]*11
print(fib_recursive(10, counts_list))
#print(counts_list)

fibs_list = [-1]*11
print(fib_top_down(10, fibs_list))

fibs_list = [-1]*6
print(fib_top_down(5, fibs_list))

fibs_list = [-1]*9
print(fib_top_down(8, fibs_list))

print(fib_bottom_up(5))
print(fib_bottom_up(10))


#fibs_list = [-1]*4
#print(fib_top_down(3, fibs_list))

#counts_list = [0]*10
#print(fib_recursive(9, counts_list))
#print(counts_list)
"""