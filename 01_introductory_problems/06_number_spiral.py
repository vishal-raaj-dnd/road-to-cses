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
    for i in range(n):
        x, y = map(int, input().split())

        if y >= x:
            if y % 2 == 0:
                print((y - 1)**2 + x)
            else:
                print(y**2 - (x - 1))
        else:
            if x % 2 == 0:
                print(x**2 - (y - 1))
            else:
                print((x - 1)**2 + y)


    

if __name__ == "__main__":
    solve()
