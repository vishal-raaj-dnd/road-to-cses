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
    for left in range(len(l)):
        char=l[left]
        count=1
        right=left+1
        while right<len(l):
            if l[right]==char:
                count+=1
            right+=1
        max_count=max(count,max_count)
    print(max_count)
    

if __name__ == "__main__":
    solve()
