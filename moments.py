"""Exact integration on a square without symbolic differentiation.
All polynomials are extended by zero, with a double zero on each edge.
Use separate real and imaginary parts and rational monomial moments.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random


def add(*polys):
    h = {}
    for f in polys:
        for k, a in f.items():
            h[k] = h.get(k,0)+a
    return {k:a for k,a in h.items() if a}


def op(f, ax=0, ay=0, dx=0, dy=0, scale=1):
    """Differentiate dx,dy times, then multiply by scale*x^ax*y^ay."""
    def fall(i,n):
        r = 1
        for k in range(n):
            r *= i-k
        return r
    return {(i+ax-dx,l+ay-dy):c*scale*fall(i,dx)*fall(l,dy)
            for (i,l),c in f.items() if i>=dx and l>=dy}


def pair(f,h):
    return sum(Q(4*a*b,(i+k+1)*(j+l+1))
               for (i,j),a in f.items() for (k,l),b in h.items()
               if not (i+k)%2 and not (j+l)%2)


def trial(seed):
    rng = Random(seed)
    f = {(i,j):rng.randrange(-5,6) for i,j in product(range(3), repeat=2)}
    for a,b in ((2,0),(0,2)):
        for _ in range(2):
            f = add(f,op(f,a,b,scale=-1))
    return f


def M(f, sign=-1):
    return add(op(f,ax=1,dy=2,scale=2),op(f,ay=1,dx=1,dy=1,scale=-2),
               op(f,dx=1,scale=sign))


def H(f,k2):
    return add(op(f,dx=2),op(f,dy=2),op(f,scale=k2))


def energy(f,dim):
    g = op(f,dx=int(dim==1),dy=int(dim==2))
    return pair(g,g)


p = Q(5,3)
k2 = Q(49,9)
bad = set()
for run in range(5):
    u,v = trial(2*run),trial(2*run+1)
    re = add(H(u,k2-p*p),op(v,dx=1,scale=-2*p))
    im = add(H(v,k2-p*p),op(u,dx=1,scale=2*p))
    lhs = pair(re,M(v))-pair(im,M(u))
    rhs = -2*p*(energy(u,2)+energy(v,2))
    assert lhs == rhs < 0
    for f in (u,v):
        assert pair({(0,0):1},M(f)) == 0
        X = add(op(f,ax=1,dx=1),op(f,ay=1,dy=1),op(f,scale=Q(1,2)))
        assert 2*pair(H(f,k2),X) == -energy(f,1)-energy(f,2)-k2*pair(f,f)
        Y = add(X,op(f,scale=Q(-1,2)))
        assert pair(X,X) == pair(Y,Y)-Q(3,4)*pair(f,f)
    mutants = {
        'sign': -rhs, 'half':rhs/2, 'longitudinal':-2*p*(energy(u,1)+energy(v,1)),
        'no conjugation':pair(re,M(v))+pair(im,M(u)),
        'omit correction':pair(re,M(v,0))-pair(im,M(u,0)),
        'flip correction':pair(re,M(v,1))-pair(im,M(u,1)),
    }
    bad.update(name for name,value in mutants.items() if value != lhs)
    print('trial',run+1,'direct imaginary part =',lhs)
assert len(bad)==6
print('10 real dilation tests; 5 complex multiplier tests, all exact')
print('rejected:',', '.join(sorted(bad)))
