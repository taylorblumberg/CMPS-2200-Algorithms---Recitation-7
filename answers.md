# CMPS 2200 Recitation 07
## Answers

**Name:** Taylor Blumberg  
**Name:** Taylor Blumberg


Place all written answers from `recitation-07.md` here for easier grading.



- **2) (2 pts)** Write a recurrence for the **work** of this algorithm and solve it. Assume the input is $n$ to compute $F_n$.  
$$ W(n) = W(n-1) + W(n-2) + 1$$

See picture below for my work:  

![alt text](PXL_20261105_013101893.jpg)
Therefore, $W(n) \in O(2^n)$ is a safe upper bound. The tightbound is likely less because there are less than $2^n$ nodes since it doesn't branch/split evenly.

- **3) (2 pts)** Write a recurrence for the **span** of this algorithm and solve it.  
Assuming parallel, the longest possible path is along the left side of the tree. Every problem simply subtracts one from the problem size ($n-1$), and each is completed with $O(1)$ work. Therefore, 

$$ S(n) = S(n-1) + 1 $$

Tree:  
n  
n-1  
n-2  
.   
.   
.  
n-n (base case is 0)

Therefore, depth of n, and each level has constant time work.
Therefore, $S(n) \in O(n)$ (assuming parallel).

- **4) (1 pt)** Inspecting the `counts` list, what interesting pattern emerges?  
A pattern very similar to the fibonnacci series emerges. Let $n$ represent the $n$ th number in the fibbonacci series and the one we are calculating with our algorithm. 0, the first number in the fibbonacci series is calculated $n-1$ times, then starting at 1, it the fibonacci series backwards, starting at the value of $n$.  
Example: We want to find the 10th number in the fibonacci series. Our algorithm outputs 55. This is the list we get: [34, 55, 34, 21, 13, 8, 5, 3, 2, 1, 1]. 0th index = 34, the 9th number in the fibonacci series, meaning we calculated 0 (the 0th number of the fibonacci series) 34 times. Then for indicies 1 through 10, is the fibonnacci series backwards, starting at the 10th number (55), going down to the 1st number of the series (1).  
34 (n=9)  
[21, 34, 21, 13, 8, 5, 3, 2, 1, 1]  
You can see the same pattern here.  
searching for 9th fib number: answer: 34  
index 0: 21 (8th fib number)  
index 1: 34 (9th fib number)  
index 2: 21 (8th fib number)  
index 3: 13 (7th fib number)  
index 4:  8 (6th fib number)  
index 5:  5 (5th fib number)  
index 6:  3 (4th fib number)  
index 7:  2 (3rd fib number)  
index 8:  1 (2nd fib number)  
index 9:  1 (1st fib number)  

- **6) (2 pts)** When computing $F_n$, what is the maximum number of times that `fib_top_down(i)` will be called for any value $i$? Based on this, what is the **work** and **span** of this algorithm?  
let `alg` denote `fib_top_down(i)` (I didn't want to write that a bunch of times because it'd be more messy).  
Example:  
n=5:  
indicies: 0   1   2   3   4   5  
fibs =  [-1, -1, -1, -1, -1, -1]    
fibs[5] = alg(4) + alg(3)  
alg(4) = alg(3) + alg(2)  
alg(3) = alg(2) + alg(1)  
alg(2) = alg(1) + alg(0)  
alg(1) returns 1 (base case)  
alg(0) return 0 (base case)  
Therefore, alg(2) sets fibs[2] = 1 and returns 1  
fibs = [-1, -1, 1, -1, -1, -1]  
move back to alg(3) = alg(2) returned 1 + alg(1) returns 1 (base case). Sets fibs[3] = 2 and then returns 2  
fibs = [-1, -1, 1, 2, -1, -1]  
move back up to alg(4) = alg(3) returned 2, now alg(2) evaluates, and fibs[2] exists now, so returns 1 from the list instead of recalculating. sets fibs[4] = 2+1 = 3 and returns 3  
fibs = [-1, -1, 1, 2, 3, -1]  
move up to alg(5) = alg(4) returns 3, alg(3) now has data at fibs[3] so returns 1 instead of recalculating, so therefore, alg(5) sets fibs[5] = 5 and returns 5.  
fibs = [-1, -1, 1, 2, 3, 5]  

n=5: 8 recursive calls  
n=8: 14 recursive calls  
n=10: 18 recursive calls  

I worked through the problem for n=5 and also used print statements to see exactly what was happening for larger problems (I commented them out after). I determined that there are $2n-2$ total recursive calls for `fib_top_down(n)`. I noticed that `fib_top_down(i-1)` is called $i-1$ times and then `fib_top_down(i-2)` is called once before memoization begins. After this, all the calls are to `fib_top_down(i-2)`, but since we've begun memoizing, these remaining recursive calls don't result in more recursive calls, they instead access the data list. They're the recurisve calls we didn't finish previously since there's two recursive calls for every time we recurse (we add them together).  For a specific number $i$, the max amount of times it can be recursivley called is two because it can be the $n-1$ value being recursed one or the $n-2$ value being recursed on and then after that, and if it's the n-2 value, it's value is saved in the list already from it being previously calculated by the n-1 call.  
Since there are $2n-2$ recursive calls, and each recursive call does O(1) work, the Work of this algorithm is $W(n) \in O(n)$ (we drop lower order terms like the plus 2 and the multiplying n by 2). The Span, assuming non-parallel, is the same: $S(n) \in O(n)$. If we assume parallel, memoization might not work exactly how we want it to because when the n-2 recurisve calls are trying to access the list, the n-1 call that set the values in the list it might not have happened yet, and thus it just calculates it recursivley which defeats the point. Therefore, we shouldn't parallelize this because there is a sequential dependence.

- **8) (2 pts)** When computing $F_n$, what is the maximum number of times that
  $F_i$ will be read from the list for any value $i$? Based on this, what is the **work** and **span** of `fib_bottom_up`?  
  
$F_i$ will be read at most 2 times from the list (similar logic to before, it will be either the n-1 recusive call or the n-2 recursive call). Since this is a loop, it is done sequentially and therefore cannot be parallelized. This means that the work and span are the same, and they are both linear. $$W(n) \in O(n)$$
$$S(n) \in O(n)$$