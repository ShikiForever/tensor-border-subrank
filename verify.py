from itertools import permutations, product
from fractions import Fraction as Q

def check(test, label):
    if not test:
        raise SystemExit('FAIL: ' + str(label))

for r in range(1, 51):
    for w in range(r):
        k = r-w
        loss = sum(max(0,min(i,j)-k) for i,j in product(range(1,r+1),repeat=2))
        check(loss == w*(w+1)*(2*w+1)//6, ('tail loss',r,w))
        for d in (0, 1, r, r*r):
            flag = lambda x:x*(r+d)-x*(x+1)//2
            check(flag(r)-flag(k) == w*d+w*(w-1)//2, ('flag',r,w,d))

for r in range(1,6):
    R=range(1,r+1)
    for p,q in product(permutations(R),repeat=2):
        if r == 5 and (p[0]!=1 or q[0]!=1):
            continue
        S=list(zip(R,p,q))
        moments = sum(i*j+i*k+j*k for i,j,k in S)
        check(Q(moments,3)>=Q(r*(r+1)*(5*r+7),24), ('moments',S))
        for shift in range(3):
            T=[s[shift:]+s[:shift] for s in S]
            heights=[max((z for x,y,z in T if x>=i and y>=j),default=0) for i,j in product(R,repeat=2)]
            for w in range(r):
                v=sum(min(r-w,h) for h in heights)
                check(v>=sum(x*y for x,y,z in T)-sum(i*i for i in range(1,w+1)),('truncation',S,shift,w))
# Balanced asymptotic example: lambda=7/100, choose the rational probe u=1/4.
lam,u=Q(7,100),Q(1,4)
check(3*lam>=Q(241,1152) and 3*lam-(u*lam-u**3/3)<Q(5,24),'strict improvement')
print('PASS: exact moment, truncation, flag and strict-improvement checks')
