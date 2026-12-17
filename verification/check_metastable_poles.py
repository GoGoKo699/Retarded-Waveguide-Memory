import mpmath as mp
mp.mp.dps = 65

def eigen_data(n,j,a):
    ell=2-2*mp.cos(mp.pi*j/n)
    p=4*mp.cos(mp.pi*j/(2*n))**2/n
    alpha=ell/(ell+a)
    kappa=a*ell*p/(ell+a)**3
    return ell,p,alpha,kappa

def full_det(n,a,z,phi):
    return mp.det(mp.matrix([[z*(i==j)+a/2*mp.exp(-(z-1j*phi)*abs(i-j)) for j in range(n)] for i in range(n)]))

def transformed(n,a,z,phi):
    s=z-1j*phi
    F=mp.zeros(n)
    for i in range(n):
        Ldiag=1 if i in [0,n-1] else 2
        Kdiag=Ldiag + 2*(mp.cosh(s)-1) + ((1-mp.exp(-s)) if i in [0,n-1] else 0)
        F[i,i]=z*Kdiag+a*mp.sinh(s)
        if i<n-1:
            F[i,i+1]=F[i+1,i]=-z
    return F

max_rel=mp.mpf(0)
max_res=mp.mpf(0)
for n in [2,3,5,8]:
  for a in map(mp.mpf,['0.25','0.8','1.4']):
    for j in range(1,n):
      ell,p,alpha,kappa=eigen_data(n,j,a)
      for phi in map(mp.mpf,['0.00005','0.000005']):
        approx=1j*(1-alpha)*phi-kappa*phi**2
        # Divide matrix by phi before determinant to avoid tiny high-rank overall scaling.
        fun=lambda w: mp.det(transformed(n,a,phi*w,phi)/phi)
        w=mp.findroot(fun,(approx/phi,(approx/phi)+mp.mpf('1e-7')),solver='secant',tol=mp.mpf('1e-55'))
        z=phi*w
        err=abs(mp.re(z)/phi**2+kappa)/kappa
        max_rel=max(max_rel,err)
        d=abs(full_det(n,a,z,phi))
        max_res=max(max_res,d)
        G=transformed(n,a,z,phi)
        v=mp.matrix(n,1)
        v[0]=1
        old=mp.mpc(0)
        for k in range(n-1):
            v[k+1]=G[k,k]*v[k]/z-old
            old=v[k]
        assert abs((G*v)[n-1])<mp.mpf('1e-51')
        Gprime=mp.matrix([[mp.diff(lambda zz:transformed(n,a,zz,phi)[i,k],z) for k in range(n)] for i in range(n)])
        Kq=(G-a*mp.sinh(z-1j*phi)*mp.eye(n))/z
        R=v*v.T*Kq/(v.T*Gprime*v)[0]
        basis=mp.matrix([mp.sqrt(2/mp.mpf(n))*mp.cos(mp.pi*j*(mp.mpf(k)+mp.mpf('0.5'))/n) for k in range(n)])
        R0=alpha*basis*basis.T
        residue_error=max(abs(x) for x in R-R0)
        if phi==mp.mpf('0.000005'):
            assert residue_error < mp.mpf('0.0001'), (n,a,j,residue_error)

        assert err < mp.mpf('1e-6'), (n,a,j,phi,err)
        # Independently check first-order imaginary coefficient and original nonlinear characteristic.
        assert abs(mp.im(z)/phi-(1-alpha)) < mp.mpf('1e-7')
        assert d < mp.mpf('1e-45'), (n,a,j,phi,d)
print("PASS: original, transformed nonlinear pole, and residue checks for every nonbright j, N=2,3,5,8")
print("max relative quadratic-width coefficient error", mp.nstr(max_rel, 12))
print("max original characteristic determinant residual",mp.nstr(max_res,12))
