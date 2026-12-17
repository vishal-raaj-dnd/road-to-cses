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
    temp=n
    if n!=1:
        print(n,end=" ")
    while temp!=1:
        if temp%2==0:
            temp=temp//2
            print(temp,end=" ")
        else:
            temp=temp*3 +1
            print(temp,end=" ")
    if n==1:
        print(1)
    

    

if __name__ == "__main__":
    solve()
