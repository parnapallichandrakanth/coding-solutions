n,s=map(int,input().split())
if s<5:
    print(0)
else:
    if 4*n>s:
        print(0)
    else:
        print(s-4*n)
