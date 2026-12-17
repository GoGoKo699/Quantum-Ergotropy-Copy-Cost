#!/usr/bin/env python3
"""Finite checks for grouped-coherence ergotropy copy-cost extension.

Only the standard library is required. These reproduce the exact covariance,
finite rank/calibration/filter identities and grouped swap moments, and sample
finite binomial-width regimes. The written proof, not sampled widths, proves
uniform asymptotic bounds; no stochastic simulation is used.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod, sqrt


def groups(n, b):
    dims = [comb(n, j) for j in range(n + 1)]
    return [dims[k:k+b] for k in range(0, n+1, b)]


def haar_covariance():
    checks = 0
    for d in range(2, 25):
        for r in range(1, d + 1):
            # The two linear constraints on E[(P/r)^tensor2] = u I + v S.
            v = F(d-r, r*d*(d*d-1))
            u = (1-v*d)/(d*d)
            assert u*d*d+v*d == 1
            assert u*d+v*d*d == F(1,r)
            for shell in range(1,d+1):
                a = F(shell,d)
                second_moment = u*shell*shell+v*shell
                variance = second_moment-a*a
                assert variance == F(d-r,r*(d*d-1))*a*(1-a)
                assert 0 <= variance <= a*(1-a)/r/d
                checks += 1
    return checks


def exact_coherent_filter():
    # Rank-one input in every group, with strictly positive but wrong shell
    # masses. A single real square root common to a group cancels in the
    # normalized output; all matrix entries are thus checkable as rationals.
    checks = 0
    for n in (4,5,6):
        d = 2**n
        for b in range(1,n+2):
            histogram, restoration_bound = [], F(0)
            group_weights = []
            for dims in groups(n,b):
                D = sum(dims)
                p = F(D,d)
                group_weights.append(p)
                amps = range(1,len(dims)+1)
                norm_sq = sum(k*k*dj for k,dj in zip(amps,dims))
                a = [F(dj,D) for dj in dims]
                x = [F(dj*k*k,norm_sq) for dj,k in zip(dims,amps)]
                assert sum(a)==sum(x)==1
                for j,kj in enumerate(amps):
                    diag_scale_sq = a[j]/x[j]
                    assert diag_scale_sq*x[j] == a[j]
                    histogram.append(p*a[j])
                    for ell,kl in enumerate(amps):
                        # Nonnegative real matrix element after filtering, squared.
                        element_sq = F(kj*kl,norm_sq)**2*diag_scale_sq*a[ell]/x[ell]
                        assert element_sq == F(1,D*D)
                # Uniform output block entries 1/D imply trace one and rank one.
                # Each unnormalized group block has a single eigenvalue p.
                restoration_bound += p*sum((u-v)**2/u for u,v in zip(a,x))/2
                checks+=1
            assert histogram == [F(comb(n,j),d) for j in range(n+1)]
            assert sum(group_weights)==1
            assert restoration_bound >= 0
    return checks


def grouped_rank_and_mass():
    checks = 0
    with localcontext() as ctx:
        ctx.prec = 100
        for n in (16,24,40,64,100,200,300):
            d = 2**n
            V = sum(comb(n,j) for j in range(n//4+1))
            for b in sorted({1,2,3,max(1,int(sqrt(n))),int(sqrt(n))+1,n//2,n+1}):
                dd = [sum(row) for row in groups(n,b)]
                pp = [F(D,d) for D in dd]
                assert sum(pp) == 1 and sum(dd) == d
                s2 = sum(p*p for p in pp)
                assert s2 <= 1
                assert s2 <= b*F(comb(n,n//2),d)
                powers = [(Decimal(p.numerator)/Decimal(p.denominator))**(Decimal(2)/3) for p in pp]
                A = sum(powers)
                # Sampled finite width regimes; these illustrative numerical
                # envelopes are not a replacement for the analytic tail proof.
                assert float(A)**1.5 <= 5*max(1,n**.25/sqrt(b))
                assert float(s2) <= 2*min(1,b/sqrt(n))
                ideals = [Decimal(V)*z/(2*A) for z in powers]
                rr = [min(D,max(1,int(z))) for D,z in zip(dd,ideals)]
                assert sum(rr)<=F(V,2)+len(rr)<=V
                for r,D,z in zip(rr,dd,ideals):
                    assert 1<=r<=D
                    if r<D:
                        assert r>=z/2
                hazard = sum(p*p/r/r for p,r,D in zip(pp,rr,dd) if r<D)
                assert float(hazard)*float(V)**2 <= 16.000001*float(A)**3
                # Exact summed Haar/Hellinger upper bound for every shell.
                expected = F(0)
                for row,r,D,p in zip(groups(n,b),rr,dd,pp):
                    if D>1:
                        expected += p*F(D-r,r*(D*D-1))*sum(1-F(dj,D) for dj in row)/2
                assert expected <= F(n+1,2*d)
                checks+=1
    return checks


def grouped_swap_moments():
    # n=3, coherences within groups diagonalize in arbitrary group-local bases.
    n=3; d=2**n; checks=0
    for b in range(1,n+2):
        dd=[sum(row) for row in groups(n,b)]
        labels=[]; eigs=[]
        for g,D in enumerate(dd):
            labels += [g]*D
            p=F(D,d)
            eigs += [p*F(k,D*(D+1)//2) for k in range(1,D+1)]
        P=sum(p*p for p in eigs); K=sum(p**3 for p in eigs)
        s2=sum(F(D,d)**2 for D in dd)
        def masked(word,pair):
            a,c=pair
            if labels[word[a]]!=labels[word[c]]:
                return None
            out=list(word); out[a],out[c]=out[c],out[a]
            return tuple(out)
        for m in (2,3,4):
            pairs=list(combinations(range(m),2)); M=len(pairs)
            first=second=F(0)
            for word in product(range(d),repeat=m):
                prob=prod(eigs[k] for k in word)
                images=[masked(word,pair) for pair in pairs]
                first+=prob*sum(x==word for x in images)
                second+=prob*sum(masked(x,pair)==word for x in images if x is not None for pair in pairs)
            assert first/M==P
            assert second/(M*M)-P*P == (M*(s2-P*P)+6*comb(m,3)*(K-P*P))/(M*M)
            checks+=1
    return checks


def main():
    print('Haar two-copy covariance identities:', haar_covariance())
    print('Coherent rank-one exact shell-filter checks:',exact_coherent_filter())
    print('Grouped mass, rank and restoration-bound cases:',grouped_rank_and_mass())
    print('Grouped swap mean/variance cases:',grouped_swap_moments())

if __name__=='__main__':
    main()
