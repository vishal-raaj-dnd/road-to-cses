"""
Problem: <Problem Name>
Category: <Category Name>
Order: <##>
Link: https://cses.fi/problemset/task/<id>
Approach: <Brief explanation of the algorithm/idea>
Time: O(?)
Space: O(?)
"""

import sys

input = sys.stdin.readline


def solve() -> None:
    n=int(input())
    sum = n*(n+1)//2
    if sum%2!=0:
        print("NO")
    else:
        sum//=2
        a=[]
        b=[]
        for i in range(n,0,-1):
            if sum-i>=0:
                sum-=i
                a.append(i)
            else:
                b.append(i)
        print("YES")
        print(len(a))
        print(*a)
        print(len(b))
        print(*b)



    

if __name__ == "__main__":
    solve()
