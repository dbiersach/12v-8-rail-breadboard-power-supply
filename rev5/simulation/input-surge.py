"""Rev5 source-side transient sensitivity. Python 3, no external dependencies.
Run from any directory. Writes a CSV beside this script. Uses a piecewise-linear
typical differential C52 curve. The D1/D2 intercept models come from case 17.
Switch off. No avalanche, source current limit, contact bounce, ESL or heat.
"""
from pathlib import Path
import csv
C52=[10,7.6,4.8,3.2,2.3,1.6,1.3,1.1,1,.9,.8]
def peak(vin,bulk,esr,L,R,dt=1e-9):
    il=vc=vb=vpk=ipk=izpk=energy=0.
    for n in range(round(500e-6/dt)):
        j=min(9,max(0,int(vc/5)))
        c=(C52[j]+(vc/5-j)*(C52[j+1]-C52[j]))*1e-6
        gb=1/esr if bulk else 0.
        g=250+gb
        a=il+250*vc+gb*vb
        v=a/g
        if v>28: v=(a+28/.6)/(g+1/.6)
        iz=max(0.,(v-28)/.6)
        if bulk: vb+=dt*(v-vb)*gb/bulk
        vc+=dt*(v-vc)*250/c
        il=max(0.,il+dt*(vin*min(1.,n*dt/1e-6)-.38-v-il*(R+.025+.04))/L)
        vpk=max(vpk,v)
        ipk=max(ipk,il)
        izpk=max(izpk,iz)
        energy+=v*iz*dt
    return [round(x,4) for x in (vpk,ipk,izpk,energy*1000)]
if __name__=='__main__':
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow('source_V C64_uF ESR_ohm L_uH cable_ohm peak_source_node_V line_A TVS_A TVS_mJ'.split())
        for v in (12,19,24):
            cases=[(0,0,1.5,.1),(100,.6,1.5,.1),(100,.25,1.5,.1),(80,.7,.5,.05),(80,.7,4,.05),(80,.6,1.5,.1),(80,.6,4,.05),(80,.1,4,.05),(120,.25,4,.05),(80,.6,.5,.05)]
            for b,e,l,r in cases:
                z=peak(v,b*1e-6,e,l*1e-6,r)
                print(v,b,e,l,r,z)
                w.writerow([v,b,e,l,r,*z])
