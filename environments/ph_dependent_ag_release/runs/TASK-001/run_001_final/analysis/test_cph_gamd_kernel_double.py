"""Exercise the compiled kernel on explicit dimensionless mathematical fixtures.
These tests do not simulate W1 or validate its force field or production sampling.
"""
from pathlib import Path
import ctypes,json,hashlib
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'tooling/experimental_cph_gamd_double';lib=ctypes.CDLL(str(D/'libcph_gamd_fixed_test.so'));f=lib.sci_cph_gamd_fixed_kernel;f.argtypes=[ctypes.c_double]*3+[ctypes.POINTER(ctypes.c_double)]*2;f.restype=ctypes.c_int

def boost(u,E=4.,k=.2):
    b=ctypes.c_double();s=ctypes.c_double();result=f(float(u),E,k,ctypes.byref(b),ctypes.byref(s));assert result==0;return b.value,s.value
assert boost(5.)==(0.,1.) and boost(1.,k=0)==(0.,1.)
a=ctypes.c_double();b=ctypes.c_double();assert f(0.,4.,-1.,ctypes.byref(a),ctypes.byref(b))!=0;assert f(-10.,4.,.2,ctypes.byref(a),ctypes.byref(b))!=0
# U_D(theta)=1-cos(theta); other atomic/protonation terms remain unscaled.
def U(theta,lam,mu):return 1-np.cos(theta)+.3*lam*np.sin(theta)+.5*lam*lam+mu*lam
h=1e-5;errors=[];wrong=[]
for theta in np.linspace(-3.,3.,41):
 for lam in np.linspace(-.1,1.1,13):
  for mu in [-1.,1.]:
   delta,scale=boost(1-np.cos(theta));theta_force=-scale*np.sin(theta)-.3*lam*np.cos(theta);lambda_force=-.3*np.sin(theta)-lam-mu
   fun=lambda t,l:U(t,l,mu)+boost(1-np.cos(t))[0]
   fd_theta=-(fun(theta+h,lam)-fun(theta-h,lam))/(2*h);fd_lambda=-(fun(theta,lam+h)-fun(theta,lam-h))/(2*h)
   errors.extend([abs(theta_force-fd_theta),abs(lambda_force-fd_lambda)]);wrong.append(abs(scale*(-np.sin(theta)-.3*lam*np.cos(theta))-fd_theta))
assert max(errors)<1e-8;assert max(wrong)>1e-2
reweight_error=[]
for mu in [-1.,1.]:
 th=np.linspace(-np.pi,np.pi,96,endpoint=False)[:,None];lam=np.linspace(-.15,1.15,81)[None,:];u=U(th,lam,mu);d=np.array([boost(x)[0] for x in (1-np.cos(th[:,0]))])[:,None];p0=np.exp(-u);p0/=p0.sum();pb=np.exp(-(u+d));pb/=pb.sum();restored=pb*np.exp(d);restored/=restored.sum();reweight_error.append(float(np.max(np.abs(restored-p0))))
assert max(reweight_error)<1e-14
result={'compiled_shared_library_loaded':True,'kernel_abi_exercised':True,'maximum_analytic_vs_finite_difference_force_error':max(errors),'wrong_total_force_scaling_negative_control_detected':True,'exact_discrete_reweighting_max_probability_error':max(reweight_error),'rejected_invalid_spring_and_nonmonotonic_parameters':True,'fixture':'Dimensionless analytic torsion plus charge-dependent interaction and two chemical potentials; not biological data','native_W1_integration_tested':False,'CE2_Gaussianity_validated':False,'production_authorized_by_these_tests':False,'library_sha256':hashlib.sha256((D/'libcph_gamd_fixed_test.so').read_bytes()).hexdigest()}
(D/'kernel_validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
