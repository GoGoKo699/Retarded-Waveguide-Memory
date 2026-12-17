from math import log, pi, sqrt
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import brentq

a=0.8
sigma=0.4
eta_star=(4/(4+a))**2
c=2*eta_star-1
d=16*a*pi*pi/(4+a)**3
K=4*a*pi*pi/(4+a)**3
for beta in [0.0,0.4,1.0]:
    nu=1-beta/2
    D=4*eta_star*K*sigma + (d if beta==0 else 0.0)
    const=c*log(0.5*sqrt(pi*c/(nu*D)))
    print("beta",beta,"c",c,"nu",nu,"constant",const)
    errors=[]
    for n in [1000,10000,100000,1000000]:
        j=np.arange(1,n)
        ell=2-2*np.cos(j*pi/n)
        p=4*np.cos(j*pi/(2*n))**2/n
        kappa=a*ell*p/(ell+a)**3
        s=sigma*n**(1+beta)
        eta=(ell/(ell+a))**2*np.exp(-2*kappa*s)
        positives=2*eta[eta>0.5]-1
        if len(positives)<3:
            print("skip",n,len(positives))
            continue
        theta=brentq(lambda theta: logsumexp(-1-theta/positives),0,c*log(n))
        probs=np.exp(-1-theta/positives)
        W=theta+np.dot(positives,probs)
        asym=c*(nu*log(n)-0.5*log(log(n)))+const
        error=W-asym
        errors.append(error)
        print(n,len(positives),W,asym,error)
    assert abs(errors[-1])<0.015,errors
print("PASS: numerical weighted-entropy constants agree within 0.015 nats at N=10^6 across three lifetime exponents")
