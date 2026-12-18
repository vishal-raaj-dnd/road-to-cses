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
    max_count=1
    count=1
    for i in range(0,len(l)-1):
        current_character = l[i]
        next_character = l[i+1]
        if current_character==next_character:
            count+=1
        else:
            max_count=max(count,max_count)
            count=1

    print(max_count)
    

if __name__ == "__main__":
    solve()
