// Experimental fixed-parameter torsional GaMD kernel. LGPL-2.1-or-later.
// This kernel is not a trained or validated production engine.
#pragma once
#include <cmath>
#include <stdexcept>
struct CphGamdBoost {double delta, scale;};
inline CphGamdBoost cphGamdBoost(double torsionEnergy, double threshold, double spring) {
 if(!std::isfinite(torsionEnergy)||!std::isfinite(threshold)||!std::isfinite(spring)||spring<0)throw std::runtime_error("Nonfinite/negative GaMD parameter");
 const double gap=threshold-torsionEnergy;
 if(gap<=0||spring==0)return {0.,1.};
 const double scale=1.-spring*gap;
 if(scale<0)throw std::runtime_error("GaMD monotonicity condition violated; no clipping allowed");
 return {.5*spring*gap*gap,scale};
}
extern "C" int sci_cph_gamd_fixed_kernel(double energy,double threshold,double spring,double* delta,double* scale) {
 try {auto r=cphGamdBoost(energy,threshold,spring);*delta=r.delta;*scale=r.scale;return 0;}catch(...){return 1;}
}
