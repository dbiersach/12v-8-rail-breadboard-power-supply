# Fixed-step switching model of the whole supply for startup and dips (numba). dt 20 ns.
import numpy as np,math
from numba import njit
@njit(cache=True)
def sim(T,adp,ilim,iload,rev,R20,R21,CG,R34,R36,sgn_isat,von_,voff,tau,Cref):
    dt=2e-8;n=int(T/dt);M=n//500;out=np.zeros((M,9))
    # converter tables: 0 +5 buck, 1 +15 boost, 2 -15 inv, 3 -5 inv
    fs=np.array([400e3,630e3,484e3,484e3]);Ipk=np.array([5.,6.6,7.5,7.5]);Vr=np.array([.596,1.229,.8,.8]);K=np.array([1/8.49,1/12.3,1/18.8,1/6.23])
    gm=np.array([240e-6,360e-6,350e-6,350e-6]);Rc=np.array([28e3,5.1e3,33e3,10e3]);Cz=np.array([2.2e-9,100e-9,22e-9,22e-9]);gl=np.array([20e-6,40e-6,30e-6,30e-6])
    gp=np.array([8.,66.,17.,17.]);sl=np.array([.3e6,.25e6,.8e6,.35e6]);Dm=np.array([.95,.9,.95,.95]);uv=np.array([3.6,2.6,4.3,4.3]);tss=np.array([5e-3,20e-3,2.1e-3,2.1e-3])
    Co=np.array([60e-6,244e-6,244e-6,254e-6]);Ron=np.array([.085,.07,.092,.092])
    iL=np.zeros(4);vo=np.zeros(4);vz=np.zeros(4);vc=np.zeros(4);ss=np.zeros(4);ph=np.array([.1,.4,.2,.7]);q=np.zeros(4);en=np.zeros(4)
    ef=np.zeros(4);vref=0.;olt=np.zeros(4)
    va=0.;il=0.;vb=0.;vcg=0.;on=0.;mxi=0.;nsw=0;vd=0.
    for k in range(n):
        t=k*dt;vs=np.interp(t,adp[0],adp[1])
        i=min(max(20*(vs-va),0.),ilim);va+=dt*(i-il)/680e-6
        # series path: cable, F1, D1, Q1, L6, L5 (merged 4.2 uH, 0.19 ohm) - Q1 as source follower limit
        vt=1.9
        imax=max(vcg-vt,0.)**2*40
        vd=max(va-il*.125-(.38+.04*il if il>.001 else .2),vb if rev==3 else 0.)
        # gate
        if rev==3:von=True
        else:
            s=vb
            a=1/R34+1/R36+1/1e4;vt2=(vd/R34+s/R36)/a;vref+=dt*(vt2-vref)/max(Cref/a,dt);von=vref>2.5
        drive=((vd-(0. if rev==3 else 2.))/R21 if von else 0.)
        g=1/R20+(1/R21 if von else 0.);vcg+=dt*(drive-vcg*g)/CG
        if vcg<0:vcg=0.
        was=on;on=1. if vcg>2.2 else (0. if vcg<2.0 else on)
        if on!=was:nsw+=1
        v=va-vb-il*.19-.38;il+=dt*v/4.2e-6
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
            vo[j]+=dt*(io-iload[j]*math.tanh(max(vo[j],0.)/.5))/Co[j]
            mxi=max(mxi,iL[j])
        vb+=dt*(il-iin-vb/20e3)/150e-6
        if vb<0:vb=0.
        if k%500==0 and k//500<M:
            m=k//500;out[m,0]=t;out[m,1]=vd;out[m,2]=vb;out[m,3:7]=vo;out[m,7]=il;out[m,8]=on
    return out,mxi,nsw
C=dict(plug=(40e-3,[[0,1e-5],[0,12]]),slow=(60e-3,[[0,20e-3],[0,12]]),slow200=(300e-3,[[0,.2],[0,12]]))
for d in(1,3,5,10,20,50):C[f"dip{d}ms"]=(.15,[[0,1e-5,.04,.04001,.04+d*1e-3,.04001+d*1e-3],[0,12,12,0,0,12]])
def go(rev,load,ilim,**p):
    q=dict(R20=1e5,R21=1e4,CG=1e-6,R34=27e3,R36=1e5,von=[0,0,0,0],voff=[0,0,0,0],tau=[0,0,0,0],Cref=0.);q.update(p);bad=[]
    for n,(T,a) in C.items():
        o,mx,ns=sim(T,np.array(a,float),ilim,np.array(load,float),rev,q["R20"],q["R21"],q["CG"],q["R34"],q["R36"],8.6 if rev==3 else 16.2,*[np.array(q[k],float) for k in("von","voff","tau")],q["Cref"])
        e=o[-100:].mean(0);ok=abs(e[3]-5.06)<.1 and abs(e[4]-15.1)<.3 and abs(e[5]-15)<.3 and abs(e[6]-5)<.1
        bad.append(f"{n}:{'ok' if ok else 'FAIL bus %.1f/%.1f/%.1f/%.1f/%.1f'%tuple(e[2:7])} sw{ns} vmax {o[:,3].max():.2f}/{o[:,4].max():.1f}/{o[:,5].max():.1f}/{o[:,6].max():.2f} pk{mx:.1f}")
    return bad

if __name__=="__main__":
    # run with: uv run --with numpy --with numba startup-and-dips.py
    R4=dict(R20=47e3,R21=1e4,CG=1e-6,von=[9.22,0,0,8.9],voff=[8.41,0,0,8.29])
    for lab,load,lim in (("22 W, 3.3 A adapter",[1,.5,.5,.5],3.3),("25 W, 3.0 A adapter",[1,.6,.6,.5],3.0)):
        print("rev 3,",lab,*go(3,load,lim),sep="\n   ");print("rev 4,",lab,*go(4,load,lim,**R4),sep="\n   ")
