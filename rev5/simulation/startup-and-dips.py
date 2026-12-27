# Fixed-step switching model of the whole supply for startup and dips (numba). dt 20 ns.
import numpy as np,math
from numba import njit
@njit(cache=False,nogil=True)
def sim(T,adp,ilim,iload,R20,R21,CG,R34,R36,sgn_isat,von_,voff,tau,Cref):
    dt=2e-8;n=int(T/dt);M=n//500;out=np.zeros((M,11))
    # converter tables: 0 +5 buck, 1 +15 boost, 2 -15 inv, 3 -5 inv
    fs=np.array([400e3,630e3,484e3,484e3]);Ipk=np.array([5.,6.6,7.5,7.5]);Vr=np.array([.596,1.229,.8,.8]);K=np.array([1/8.50,1/12.3,1/18.8,1/6.23])
    gm=np.array([240e-6,360e-6,350e-6,350e-6]);Rc=np.array([28e3,5.1e3,33e3,10e3]);Cz=np.array([2.2e-9,100e-9,22e-9,22e-9]);gl=np.array([20e-6,40e-6,30e-6,30e-6])
    gp=np.array([8.,66.,17.,17.]);sl=np.array([.3e6,.25e6,.8e6,.35e6]);Dm=np.array([.95,.9,.95,.95]);uv=np.array([3.6,2.6,4.3,4.3]);tss=np.array([5e-3,20e-3,2.1e-3,2.1e-3])
    Co=np.array([52e-6,229e-6,229e-6,247e-6]);Ron=np.array([.085,.07,.092,.092])
    iL=np.zeros(4);vo=np.zeros(4);vz=np.zeros(4);vc=np.zeros(4);ss=np.zeros(4);ph=np.array([.1,.4,.2,.7]);q=np.zeros(4);en=np.zeros(4)
    ef=np.zeros(4);vref=0.;olt=np.zeros(4)
    va=0.;il=0.;vb=0.;vcg=0.;on=0.;mxi=0.;nsw=0;vd=0.;vin=0.;icab=0.;ramp=0.;ue=False;vf=0.;u11=False;v5=0.;r5=0.;pk8=0.;pk11=0.
    for k in range(n):
        t=k*dt;vs=np.interp(t,adp[0],adp[1])
        i=min(max(20*(vs-va),0.),ilim);va+=dt*(i-icab)/680e-6
        # Effective upstream bulk C64 + C52. Lump ESR and line resistance.
        icab=max(0.,icab+dt*(va-vin-.38-.195*icab)/1.5e-6)
        vin=max(0.,vin+dt*(icab-il)/105e-6)
        vd=vin
        imax=max(vcg-2.,0.)**2*20
        # gate
        s=vb
        a=1/R34+1/R36+1/1e4;vt2=(vd/R34+s/R36)/a;vref+=dt*(vt2-vref)/max(Cref/a,dt);von=vref>2.5
        drive=((vd-2.)/R21 if von else 0.)
        g=1/R20+(1/R21 if von else 0.);vcg+=dt*(drive-vcg*g)/CG
        if vcg<0:vcg=0.
        was=on;on=1. if vcg>2.2 else (0. if vcg<2.0 else on)
        if on!=was:nsw+=1
        v=vd-vb-il*.105;il+=dt*v/2.7e-6
        if il>imax:il=imax
        if il<0:il=0.
        iin=0.
        for j in range(4):
            sup=vb+(vo[j] if j>=2 else 0.)
            ef[j]+=dt*(sup-ef[j])/max(tau[j],dt)
            en[j]=1. if sup>(uv[j]-.15 if en[j]>.5 else uv[j]) and ef[j]>(voff[j] if en[j]>.5 else von_[j]) else 0.
            if j>=2 and ss[j]>=1. and K[j]*vo[j]<.5*Vr[j]:ss[j]=K[j]*vo[j]/Vr[j]*.5
            if en[j]>.5:ss[j]=min(ss[j]+dt/tss[j],1.)
            else:ss[j]=0.;vz[j]*=.999;vc[j]*=.999
            fb=K[j]*vo[j];r=fb/Vr[j];f=fs[j]*(1. if j==1 else (.125 if r<.25 else .25 if r<.5 else .5 if r<.75 else 1.))
            if en[j]>.5:
                e=min(max(gm[j]*(Vr[j]*ss[j]-fb),-gl[j]),gl[j]);vm=vz[j]+e*Rc[j];vz[j]+=dt*e/Cz[j];top=Ipk[j]/gp[j]+.1;vz[j]=min(max(vz[j],0.),top);vc[j]=min(max(vm,0.),top)
            ph[j]+=dt*f
            if ph[j]>=1:
                ph[j]-=1
                if en[j]>.5 and vc[j]*gp[j]>.2:q[j]=1.
            if q[j]>.5 and (ph[j]>Dm[j] or en[j]<.5 or (iL[j]>min(vc[j]*gp[j],Ipk[j])-sl[j]*ph[j]/fs[j] and ph[j]>.05)):q[j]=0.
            L=10e-6*max(1-math.tanh(iL[j]/sgn_isat)**2,.1);rl=.05
            if j==0:
                vsw=vb-iL[j]*Ron[j] if q[j]>.5 else -.01-.04*iL[j]
                iL[j]+=dt*(vsw-vo[j]-rl*iL[j])/L
                if iL[j]<0:iL[j]=0.
                iin+=iL[j]*q[j];io=iL[j]
            elif j==1:
                if q[j]>.5:dv=vb-iL[j]*(Ron[j]+rl);io=0.
                else:dv=vb-vo[j]-.38-iL[j]*(.04+rl);io=iL[j]
                iL[j]+=dt*dv/L
                if iL[j]<0:iL[j]=0.
                iin+=iL[j]
            else:
                if q[j]>.5:dv=vb-iL[j]*(Ron[j]+rl);io=0.;iin+=iL[j]
                else:dv=-vo[j]-.38-iL[j]*(.04+rl);io=iL[j]
                iL[j]+=dt*dv/L
                if iL[j]<0:iL[j]=0.
            demand=iload[j]*math.tanh(max(vo[j],0.)/.5)
            if j==0:
                # TPS259470A approximate UV/OV hysteresis and ideal reverse blocking.
                # U2 equivalent 10 mA ahead of U11. Converter-level loads lumped after U11.
                u11=vo[0]>(3.47 if u11 else 3.82) and vo[0]<(5.77 if u11 else 5.24)
                r5=min(r5+dt*2000./4.7,vo[0]) if u11 else 0.
                i5=min(1.515,max((r5-v5)/.035,0.)) if u11 else 0.
                v5=max(0.,v5+dt*(i5-iload[0]*math.tanh(v5/.5))/14e-6)
                demand=i5+vo[0]/2200.+.01*math.tanh(vo[0]/.5)
                pk11=max(pk11,i5)
            if j==1:
                # eFuse, lumped effective load capacitance, no thermal retry model
                ue=vo[1]>(12.33 if ue else 12.79) and vo[1]<17.1
                ramp=min(ramp+dt*4.86e-6/4.77e-9,vo[1]) if ue else 0.
                demand=min(1.19,max((ramp-vf)/.09,0.)) if ue else 0.
                pk8=max(pk8,demand)
                vf=max(0.,vf+dt*(demand-iload[1]*math.tanh(vf/.5))/14e-6)
            vo[j]+=dt*(io-demand)/Co[j]
            mxi=max(mxi,iL[j])
        vb+=dt*(il-iin-vb/20e3)/136e-6
        if vb<0:vb=0.
        if k%500==0 and k//500<M:
            m=k//500;out[m,0]=t;out[m,1]=vd;out[m,2]=vb;out[m,3:7]=vo;out[m,7]=il;out[m,8]=on;out[m,9]=vf;out[m,10]=v5
    return out,mxi,nsw,pk8,pk11

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv
# Converter-equivalent currents in A including all downstream demands.
profiles=[(.002,.015,.015,.002),(.45,.55,.4,.4),(.5,.45,.45,.5),(.1,.55,1.,.1),(.5,.5,.75,.5),(1.,.5,.5,1.),(1.,.6,.6,.5),(1.,.5,.5,.5)]
def test(pair):
    load,dip=pair
    if dip==0: evt=[[0.,1e-5],[0.,12.]]
    elif dip<0: evt=[[0.,-dip*.001],[0.,12.]]
    else: evt=[[0.,1e-5,.080,.08001,.080+dip*.001,.08001+dip*.001],[0.,12.,12.,0.,0.,12.]]
    T=.120 if dip==0 else .31 if dip==-200 else .23
    o,mx,ns,pk8,pk11=sim(T,np.array(evt),3.,np.array(load),47e3,1e4,1e-6,27e3,1e5,16.2,
        np.array([9.22,0.,0.,8.9]),np.array([8.41,0.,0.,8.29]),np.zeros(4),0.)
    v=o[:,[10,9,5,6]]
    ref=np.array([5.066,15.117,15.04,4.984])
    final=v[-500:]
    ok=np.all(np.abs(final/ref-1.)<.05)
    return [*load,dip,T,round(mx,3),round(pk8,4),round(pk11,4),*np.round(final.mean(0),3),*np.round(v.max(0),3),'PASS' if ok else 'REVIEW']
if __name__=='__main__':
    cases=[(l,d) for l in profiles for d in [0,-20,-200,1,3,5,10,20,50]]
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow('load5 load15 loadNeg15 loadNeg5 dip_ms_or_negative_ramp_ms duration_s pk_A pkU8_A pkU11_A end5 end15 endNeg15mag endNeg5mag max5 max15 maxNeg15mag maxNeg5mag last5ms'.split())
        with ThreadPoolExecutor(4) as ex:
            for row in ex.map(test,cases):
                w.writerow(row);f.flush()
                print(row,flush=True)
