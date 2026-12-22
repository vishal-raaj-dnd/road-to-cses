d={}
s=input()
for char in s:
    d[char]=d.get(char,0)+1
odd=0
mid=""
left=""
for char,count in d.items():
    if count%2!=0:
        odd+=1
        mid=char
    left+=char*(count//2)
if odd>1:
    print("NO SOLUTION")
else:
    print(left+mid+left[::-1])
