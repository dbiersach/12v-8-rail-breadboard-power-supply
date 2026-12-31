* Rev 10 LM76003 stage loss in W versus approximate mean winding current in A
* TI SNVSAK0A Figure 32, 12 V buck, 500 kHz forced PWM. Endpoints held outside table
.func watts24(a) table(a, .01,.39222, .05,.36742, .1,.36353, .2,.36729, .3,.37116, .4,.38142, .5,.39845, .6,.41691, .7,.43918, .8,.46439, .9,.49307, 1,.52003, 1.25,.60676)
.func watts48(a) table(a, .01,.84254, .05,.79041, .1,.78371, .2,.78631, .3,.79287, .4,.80673, .5,.82612, .6,.85169, .7,.88964, .8,.92395, .9,.96166, 1,.99953, 1.25,1.10721)
.func stage_loss(a,s) {curve_scale}*(watts24(a)+(watts48(a)-watts24(a))*limit((s-24)/24,0,1))+{bias_a}*max(s-12/.94,0)
.func input_amps(vb,vo,io,r) (vo*io+r*stage_loss(io*(1+vo/max(vb,4)),vb+vo))/max(vb,4)
Bdraw4 bus 0 I=input_amps(V(bus),max(-V(rawn15),0),V(ctrl4),V(ramp4))
Bdraw6 bus 0 I=input_amps(V(bus),max(-V(rawn12),0),V(ctrl6),V(ramp6))
