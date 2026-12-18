import warnings
with warnings.catch_warnings():
 warnings.simplefilter('ignore',RuntimeWarning)
 shifted=[]; spread=[]; per_pep_all=[]; ref_profiles=[]
 for p,rr in groups.items():
  y=np.log2(np.array([[float(r[c]) if r[c] else np.nan for c in samples] for r in rr])); a=np.nanmedian(y,axis=1); z=y-a[:,None]; profile=np.nanmedian(z,axis=0); resid=z-profile[None,:]
  peprms=np.nanmedian(np.abs(resid),axis=1); per_pep_all.extend(peprms[np.isfinite(peprms)])
  ctl=np.nanmedian(y[:,:3],axis=1); trt=np.nanmedian(y[:,3:],axis=1); fcs=trt-ctl; fcs=fcs[np.isfinite(fcs)]
  spread.append(np.median(np.abs(fcs-np.median(fcs))) if len(fcs) else np.nan)
  shifted.append((p,len(rr),float(np.median(np.abs(resid))),float(np.nanmax(peprms)),float(np.median(np.abs(fcs-np.median(fcs)))) if len(fcs) else np.nan))
  ref_profiles.append(profile)
print('per peptide residual MAD quantiles',np.percentile(per_pep_all,[0,25,50,75,90,95,99,100]))
print('FC median abs dev between peptide quantiles',np.nanpercentile(spread,[0,50,75,90,95,99,100]))
print('protein residual > .3',sum(r[2]>.3 for r in shifted),'max per peptide residual > .5',sum(r[3]>.5 for r in shifted))
print('unreliable examples aggregates',sorted(shifted,key=lambda r:r[3],reverse=True)[:12])
