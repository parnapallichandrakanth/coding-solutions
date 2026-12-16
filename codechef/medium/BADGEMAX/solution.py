# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    A=list(map(int,input().split()))
    s=list()
    dup=list()
    for i in A:
        if i in s:
            dup.append(i)
        else:
            s.append(i)
    cnt=0
    new=0
    for i in A:
        if i in dup:
            cnt+=1
        else:
            new+=1
    if new==1:
        cnt+=1
    elif new>1:
        cnt+=2
    print(cnt)