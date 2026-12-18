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
    l = list(map(int, input().split()))

    count = 0

    for i in range(n-1):
        if l[i] > l[i+1]:
            count += l[i] - l[i+1]
            l[i+1] = l[i]

    print(count)

    

if __name__ == "__main__":
    solve()
