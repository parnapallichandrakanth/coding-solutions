# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    A=list(map(int,input().split()))
    s=list()
    cnt=0
    for i in A:
        if i in s:
            if i!=s[-1]:
                cnt+=1 
        s.append(i)
    print(cnt)
                