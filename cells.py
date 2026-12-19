"""Rational checks on comb lengths and seam gates, not a proof by sampling."""
from fractions import Fraction as F


def obstacles(cols, tau, old):
    """Angles in turns. Bars and isolated old rays on one outer seam."""
    bars = [((j+tau)/cols, (j+1-tau)/cols) for j in range(cols)]
    for x in old:
        assert (x*cols).denominator==1
        bars.append((x,x))
    bars.sort()
    mids = [(l+r)/2 for l,r in bars]
    assert len(set(mids))==len(bars)
    # A positive gate across this seam between every pair of upcoming rays.
    for i,(_,right) in enumerate(bars):
        k = (i+1)%len(bars)
        shift = int(not k)
        left = bars[k][0]+shift
        gate = (right+left)/2
        assert mids[i]<=right<gate<left<=mids[k]+shift
    return mids


def lengths(tau,w,levels=8):
    goal = w/(1-tau)
    rem=[(tau,1-tau)]
    assert 0 < goal < 1-2*tau
    for n in range(1,levels+1):
        # Remove gaps using absolute lengths of the deleted intervals.
        cut = (1-2*tau-goal)/2**(2*n-1)
        new=[]
        for a,b in rem:
            m=(a+b)/2
            assert a < m-cut/2 < m+cut/2 < b
            new.extend(((a,m-cut/2),(m+cut/2,b)))
        rem=new
        total=sum(b-a for a,b in rem)
        assert total==goal+(1-2*tau-goal)/2**n
    future=(1-2*tau-goal)/2**levels
    assert (total-future)*(1-tau)==w
    return rem


count=cases=0
for t in (F(1,32),F(1,1000),F(1,10**12)):
    old=[]
    for N in (4,8,32,64,128,512):
        old=obstacles(N,t,old)
        count+=len(old)
    for f in (8*t,9*t,F(1,2),1-9*t,1-8*t):
        lengths(t,f)
        cases+=1
print(count,'cyclic seam gates; 3 angular grids with skipped refinements')
print(cases,'length tests with 8 levels each; remaining tail summed exactly')
for name,test in [
    ('non-nested grid',lambda:obstacles(6,F(1,32),[F(1,8)])),
    ('closed seam gates',lambda:obstacles(4,F(0),[])),
    ('insufficient length',lambda:lengths(F(1,32),F(31,32))),
]:
    try:
        test()
    except AssertionError:
        print('rejected:',name)
    else:
        raise AssertionError(name)
