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
    n = int(input())
    for i in range(1,n+1):
        total=(i**2 * (i**2-1))//2
        attack=4*(i-1)*(i-2)
        print(total-attack)



    

if __name__ == "__main__":
    solve()
