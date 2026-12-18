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
    l=list(input())
    max_count=0
    count=0
    for i in range(1,len(l)):
        if l[i]==l[i-1]:
            count+=1
        else:
            max_count=max(max_count,count)
            count=0
    print(max_count)
    

if __name__ == "__main__":
    solve()
