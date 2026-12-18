"""Check the finite obstruction against jet ranks using exact arithmetic."""
from math import prod
from itertools import combinations
from sympy import Matrix, Symbol, Poly, QQ

z=Symbol('z')

def matrices(F,roots,b):
    assert F and b>max(F)
    D=Poly(prod((z-a)**r for a,r in roots),z,domain=QQ)
    d=D.degree()
    degrees=[b-1-n for n in F]
    columns=[Poly(z**m,z,domain=QQ).rem(D) for m in degrees]
    residues=Matrix(d,len(F),lambda k,i: columns[i].nth(k))
    rows=[(a,j) for a,r in roots for j in range(r)]
    def entry(m,a,j):
        if j>m:
            return 0
        return prod(range(m-j+1,m+1))*a**(m-j)
    jets=Matrix([[entry(m,a,j) for m in degrees] for a,j in rows])
    V=Matrix([[entry(m,a,j) for m in range(d)] for a,j in rows])
    assert V.det()!=0 and V*residues==jets
    assert jets.rank()==residues.rank()
    return jets

count=0
for roots in [[(1,1)],[(1,3)],[(1,1),(-1,1)],[(-2,2),(1,2)]]:
    d=sum(r for a,r in roots)
    for size in range(1,d+2):
        for F in combinations(range(-3,4),size):
            J=matrices(F,roots,max(F)+1)
            alt=matrices(F,roots,max(F)+4)
            rank=J.rank()
            assert rank==alt.rank()
            if size>d:
                assert rank<size
            if max(F)-min(F)+1==size:
                assert rank==min(d,size)
            if len(roots)==1 and roots[0][0]==1 and size==d:
                assert J.det()==prod(a-b for a,b in combinations(F,2))
            count+=1
assert matrices([0,2],[(1,1),(-1,1)],3).rank()==1
assert matrices([0,1],[(1,1),(-1,1)],2).rank()==2
print("Exact finite-set cases",count,"with two shifts each")
print("Symmetric singularities at +/-1 distinguish {0,2} from {0,1}.")
