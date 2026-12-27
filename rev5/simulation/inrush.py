"""Linear-ramp sensitivity, not an SOA or thermal pass. See design-and-verification.md."""
from pathlib import Path
import csv
with Path(__file__).with_suffix('.csv').open('w',newline='') as fp:
    w=csv.writer(fp)
    w.writerow('part vin_V timing_nF speed_factor on_board_uF external_uF load_A ramp_ms cap_mA total_A nominal_limit_A room_A pass_energy_mJ'.split())
    for ref,v,cap,css,limit in [('U8',15.117,32.53,4.7,1.19),('U8-old',15.117,32.53,22.,1.19),('U11',5.066,22.1,4.7,3334/2200)]:
        for k in (1.,1.5):
            sr=k*(2/css if ref=='U11' else 1/(.206*(css+.07))) # V/ms
            ms=v/sr
            for load in (0.,.6,1.):
                for ext in (0.,47.,100.,220.,470.,1000.):
                    ma=(cap+ext)*sr
                    total=load+ma/1000
                    # Constant load from 0 V, ideal cap, constant VIN, no limiting
                    w.writerow([ref]+[round(z,5) for z in (v,css,k,cap,ext,load,ms,ma,total,limit,limit-total,v*total*ms/2)])
