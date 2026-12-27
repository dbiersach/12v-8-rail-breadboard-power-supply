* Independent warm start, finite switch-node capacitance and slower transitions
* Rev 5, switched circuit for nominal 12 V / room temperature
* Board ground is node 0. Cable return lands at GND_IN (gin).
* Simple 3 A source characteristic into a 680 uF precharged reservoir.
Vadapter src gin 12
Bsource src reservoir I=limit(V(src,reservoir)/.035,0,3)
Csource reservoir gin 680u Rser=40m IC=12
Lcable reservoir jack 1.5u Rser=100m
RF1 jack fused 25m
RF3 fn15 n15v_out 80m
RF4 fn5 n5v_out 80m
* Filter winding leakage equivalents, common-mode coupling excluded
L5a lc bus .25u Rser=15m
L5b 0 gin .25u Rser=15m
L6 qout lc 2.2u Rser=10m
* Q1 P-channel fit and SW1 ON, Q2 and ATL431A sink approximations
M_Q1 qout q1_g tp1 tp1 PM
.model PM VDMOS(pchan Vto=-2.2 Kp=40 Rd=9m Rs=5m Cgs=3n Cgdmax=1n Cgdmin=.2n Cjo=.3n mtriode=1)
R_SW1 q1_swg u9_k 50m
Q_Q2 q1_g q2_b tp1 PN
.model PN PNP(Is=1e-14 Bf=100 Cje=10p Cjc=8p Tf=.4n Tr=50n)
BU9 u9_k gin I=limit(5*(V(u9_r,gin)-2.5),0,.1)*limit((V(u9_k,gin)-.9)*2,0,1)+30u*limit(V(u9_k,gin),0,1)
BU10 u10_k gin I=limit(5*(V(u10_r,gin)-2.5),0,.1)*limit((V(u10_k,gin)-.9)*2,0,1)+30u*limit(V(u10_k,gin),0,1)
Ck9 u9_k gin 50p IC=1
Ck10 u10_k gin 50p IC=11.61
* Fitted resistors (including dividers, compensation and LED loads)
R1 p5 u1_fb 75k
R2 u1_fb 0 10k
R3 tp5 u3_fb 113k
R4 u3_fb 0 10k
R5 u3_freq 0 75k
R6 u3_comp u3_cz 5.1k
R7 u4_rt n15 200k
R8 0 u4_fb 178k
R9 u4_fb n15 10k
R10 u4_comp u4_cz 33k
R11 u7_rt n5 200k
R12 0 u7_fb 52.3k
R13 u7_fb n5 10k
R14 u7_comp u7_cz 10k
R15 tp5 u8_uv 82k
R16 u8_uv 0 10k
R17 tp5 u8_ov 113k
R18 u8_ov 0 10k
R19 u8_ilim 0 113k
R20 tp1 q1_g 47k
R21 q1_g q1_swg 10k
R26 0 led1_a 10k
R27 0 led2_a 10k
R28 0 led3_a 2k
R29 p3v3_out led4_a 1k
R30 p5v_out led5_a 2k
R31 p12v_out led6_a 10k
R32 p15v_out led7_a 10k
R33 tp5 led8_a 10k
R34 tp1 u9_r 27k
R35 u9_r gin 10k
R36 qout u9_r 100k
R37 tp1 u10_r 47k
R38 u10_r gin 10k
R39 u10_k q2_b 10k
R40 tp1 q2_b 10k
R41 bus u1_en 178k
R42 u1_en 0 27k
R43 bus u7_en 178k
R44 u7_en n5 27k
R45 p12v_out 0 2.2k
R46 0 n12v_out 2.2k
R47 f5 u11_uv 33k
R48 u11_uv u11_ov 5.1k
R49 u11_ov 0 10k
R50 u11_ilm 0 2.2k
R51 f5 0 2.2k
* Cbulk ESR per project. capfactor scales only the large ceramics.
C1 bus 0 100u Rser=.60 IC=11.61
C2 bus 0 {10u*capfactor} Rser=5m IC=11.61
C3 bus 0 {10u*capfactor} Rser=5m IC=11.61
C5 bus 0 100n Rser=10m IC=11.61
C6 p5 u1_fb 100p IC=4.47
C7 p5 0 {22u*capfactor} Rser=5m IC=5.066
C8 p5 0 {22u*capfactor} Rser=5m IC=5.066
C9 f5 0 {22u*capfactor} Rser=5m IC=5.066
C10 f5 0 100n Rser=10m IC=5.066
C11 p5 0 {4.7u*capfactor} Rser=5m IC=5.066
C12 p3v3_out 0 {10u*capfactor} Rser=5m IC=3.3
C13 p3v3_out 0 100n Rser=10m IC=3.3
C14 bus 0 {10u*capfactor} Rser=5m IC=11.61
C15 bus 0 {10u*capfactor} Rser=5m IC=11.61
C16 u3_cz 0 100n IC=0.006
C17 u3_comp 0 100p IC=0.006
C18 u3_ss 0 100n IC=1
C19 tp5 0 220u Rser=.028 IC=15.117
C20 tp5 0 {22u*capfactor} Rser=5m IC=15.117
C21 tp5 0 {22u*capfactor} Rser=5m IC=15.117
C22 p15v_out 0 {22u*capfactor} Rser=5m IC=15.117
C23 p15v_out 0 100n Rser=10m IC=15.117
C24 tp6 0 330n Rser=10m IC=15.117
C25 p12v_out 0 {10u*capfactor} Rser=5m IC=12
C26 p12v_out 0 100n Rser=10m IC=12
C27 bus n15 {10u*capfactor} Rser=5m IC=26.65
C28 bus n15 {10u*capfactor} Rser=5m IC=26.65
C29 bus 0 {10u*capfactor} Rser=5m IC=11.61
C31 u4_cz n15 22n IC=0.03
C32 u4_comp n15 100p IC=0.03
C33 0 n15 220u Rser=.028 IC=15.04
C34 0 n15 {22u*capfactor} Rser=5m IC=15.04
C35 0 n15 {22u*capfactor} Rser=5m IC=15.04
C36 0 fn15 {22u*capfactor} Rser=5m IC=15.04
C37 0 fn15 100n Rser=10m IC=15.04
C38 0 n15 1u Rser=10m IC=15.04
C39 0 n12v_out {10u*capfactor} Rser=5m IC=12
C40 0 n12v_out 100n Rser=10m IC=12
C41 bus n5 {10u*capfactor} Rser=5m IC=16.594
C42 bus n5 {10u*capfactor} Rser=5m IC=16.594
C43 bus 0 {10u*capfactor} Rser=5m IC=11.61
C45 u7_cz n5 22n IC=0.03
C46 u7_comp n5 100p IC=0.03
C47 0 n5 220u Rser=.028 IC=4.984
C48 0 n5 {22u*capfactor} Rser=5m IC=4.984
C49 0 n5 {22u*capfactor} Rser=5m IC=4.984
C50 0 fn5 {22u*capfactor} Rser=5m IC=4.984
C51 0 fn5 100n Rser=10m IC=4.984
C52 tp1 gin {10u*capfactor} Rser=5m IC=11.61
C53 qout gin {10u*capfactor} Rser=5m IC=11.61
C54 lc gin {10u*capfactor} Rser=5m IC=11.61
C55 u8_ss 0 4.7n IC=18
C56 tp5 0 100n Rser=10m IC=15.117
C61 tp1 q1_g 1u IC=8.61
C62 p5v_out 0 {22u*capfactor} Rser=5m IC=5.066
C63 p3v3_out 0 {22u*capfactor} Rser=5m IC=3.3
C64 tp1 gin 100u Rser=.60 IC=11.61
C65 bus n15 100n Rser=10m IC=26.65
C66 bus n5 100n Rser=10m IC=16.594
C67 u11_slew 0 4.7n IC=6
C68 p5v_out 0 100n Rser=10m IC=5.066
LFB1 p5 f5 .30u Rser=40m Rpar=200
LFB2 tp6 p15v_out .30u Rser=40m Rpar=200
LFB3 n15 fn15 .30u Rser=40m Rpar=200
LFB4 n5 fn5 .30u Rser=40m Rpar=200
D1 fused tp1 SCH
D2 gin tp1 TV24
D3 u3_sw tp5 SCH
D4 n15 u4_sw SCH
D5 n15 0 SCH
D6 n12v_out 0 SCH
D7 n5 u7_sw SCH
D8 n5 0 SCH
D9 0 p12v_out SCH
D10 0 p15v_out SCH
D11 0 p5v_out SCH
D12 0 p3v3_out SCH
D13 0 p5v_out TV5
D14 q1_g tp1 Z15
DLED1 led1_a n15v_out GREEN
DLED2 led2_a n12v_out GREEN
DLED3 led3_a n5v_out GREEN
DLED4 led4_a 0 GREEN
DLED5 led5_a 0 GREEN
DLED6 led6_a 0 GREEN
DLED7 led7_a 0 GREEN
DLED8 led8_a u8_flt RED
.model GREEN D(Ron=50 Roff=1G Vfwd=2.1)
.model RED D(Ron=50 Roff=1G Vfwd=1.8)
.model SCH D(Ron=40m Roff=10Meg Vfwd=.38 epsilon=.01)
.model TV24 D(Ron=.6 Roff=100Meg Vfwd=.8 Vrev=28)
.model TV5 D(Ron=.25 Roff=100Meg Vfwd=.8 Vrev=6.6)
.model Z15 D(Ron=5 Roff=100Meg Vfwd=.7 Vrev=15)
* Power inductors. Sense elements are ideal, series zero-volt meters.
L1 u1_sw i1s 10u Rser=40m
V1s i1s p5 0
L2 bus i2s 10u Rser=36m
V2s i2s u3_sw 0
L3 u4_sw i3s 10u Rser=36m
V3s i3s 0 0
L4 u7_sw i4s 10u Rser=36m
V4s i4s 0 0
H1sense i1 0 V1s 1
H2sense i2 0 V2s 1
H3sense i3 0 V3s 1
H4sense i4 0 V4s 1
* U1 compensation is an estimate. Its low-side device uses diode emulation.
Ru1c u1_comp u1_cz 28k
Cu1c u1_cz 0 2.2n IC=0.044
Cu1p u1_comp 0 33p IC=0.044
Dlow 0 u1_sw DL
.model DL D(Ron=40m Roff=10Meg Vfwd=.01 epsilon=.01)
* Normalized (0 to 1 V) soft start ramps. U3 uses C18, U4 EN open.
Rref1 ss1 0 1T
Rref4 ss4 0 1T
Rref7 ss7 0 1T
Rref3 u3_ss 0 1T
Rref8 u8_ss 0 1T
Rref11 u11_slew 0 1T
Cstart1 ss1 0 1n IC=1
Cstart4 ss4 0 1n IC=1
Cstart7 ss7 0 1n IC=1
Bstart1 0 ss1 I=if(V(u1_en)>1.215,limit((1-V(ss1))*1m,0,.2u),-V(ss1)*.001)
Bstart3 0 u3_ss I=if(V(bus)>2.6,limit((1-V(u3_ss))*1m,0,5u),-V(u3_ss)*.01)
Bstart4 0 ss4 I=if(V(bus,n15)>4.3,limit((1-V(ss4))*1m,0,.473u),-V(ss4)*.001)
Bstart7 0 ss7 I=if(V(u7_en,n5)>1.2,limit((1-V(ss7))*1m,0,.473u),-V(ss7)*.001)
* Switch terminals, FB, local return, COMP, inductor current, soft start
XU1 bus u1_sw u1_fb 0 u1_comp i1 ss1 PWM fs=400k ronx=.085 vrf=.596 gm=240u gp=8 sl=.30Meg pk=5 dm=.95 ph=.3u
XU3 u3_sw 0 u3_fb 0 u3_comp i2 u3_ss PWM fs=630k ronx=.070 vrf=1.229 gm=360u gp=66 sl=.25Meg pk=6.6 dm=.9 ph=0
XU4 bus u4_sw u4_fb n15 u4_comp i3 ss4 PWM fs=484k ronx=.092 vrf=.8 gm=350u gp=17 sl=.80Meg pk=7.5 dm=.95 ph=0
XU7 bus u7_sw u7_fb n5 u7_comp i4 ss7 PWM fs=484k ronx=.092 vrf=.8 gm=350u gp=17 sl=.35Meg pk=7.5 dm=.95 ph=.5u
* Behavioral peak-current PWM from the project control estimates.
* The actual external divider and compensation nodes drive each controller.
.subckt PWM a b fb ref comp is ss params: fs=1 ronx=1 vrf=1 gm=1 gp=1 sl=1 pk=1 dm=.95 ph=0
Vclk ck 0 PULSE(0 1 {ph} 5n 5n 60n {1/fs})
Vramp rp 0 PULSE(0 1 {ph} {1/fs-10n} 5n 1n {1/fs})
Vd dmnode 0 PULSE(0 1 {ph+dm/fs} 5n 5n {(1-dm)/fs-30n} {1/fs})
Bg ref comp I=limit(gm*(vrf*V(ss)-V(fb,ref)),-30u,30u)
Rg comp ref 10Meg
Dcl ref comp DCL
.model DCL D(Ron=1 Roff=1G Vfwd=.001 Vrev={pk/gp})
Bs s 0 V=if((V(ck)>.5)&(V(comp,ref)*gp>.20)&(V(ss)>.001),1,0)
Br r 0 V=max(V(dmnode),min(1-V(ck),limit(.5+50*(V(is)-min(V(comp,ref)*gp,pk)+sl*V(rp)/fs),0,1)))
A1 s r 0 0 0 0 q 0 SRFLOP Trise=12n Td=5n
S1 a b q 0 SWM
.model SWM SW(Ron={ronx} Roff=10Meg Vt=.5 Vh=-.49)
.ends PWM
* Output switches: ramp to a voltage ceiling, then operate as resistances
* with unidirectional, current-limited transfer. No latch, retry or foldback.
Bok8 ok8 0 V=if((V(u8_uv)>1.39)&(V(u8_ov)<1.39),1,0)
Bok11 ok11 0 V=if((V(u11_uv)>1.2)&(V(u11_ov)<1.2),1,0)
Bss8 0 u8_ss I=if(V(ok8)>.5,limit((18-V(u8_ss))*.001,0,4.783u),-V(u8_ss)*.001)
Bss11 0 u11_slew I=if(V(ok11)>.5,limit((6-V(u11_slew))*.001,0,2u),-V(u11_slew)*.001)
BU8 tp5 tp6 I=limit((min(V(tp5),V(u8_ss))-V(tp6))/.090,0,1.19)
BU11 f5 p5v_out I=limit((min(V(f5),V(u11_slew))-V(p5v_out))/.028,0,1.515)
Bflt u8_flt 0 I=if(V(ok8)>.5,V(u8_flt)*1n,V(u8_flt)/26)
* Linear pass currents are drawn from parent rails. Assumed simple dropout and Rout.
BU2 p5 p3v3_out I=limit((min(V(p5)-.35,3.3)-V(p3v3_out))/.05,0,1.2)
BU5 tp6 p12v_out I=limit((min(V(tp6)-2,12)-V(p12v_out))/.10,0,.5)
BU6 n12v_out n15 I=limit((min(-V(n15)-2,12)+V(n12v_out))/.10,0,.5)
* Estimated ground currents at operating voltage
Biq5 tp6 0 I=.005*limit(V(tp6)/10,0,1)
Biq6 0 n15 I=.004*limit(-V(n15)/10,0,1)
Biq2 p5 0 I=.0005*limit(V(p5)/3,0,1)

Cds1 u1_sw 0 150p Rser=2 IC=0
Cds2 u3_sw 0 150p Rser=2 IC=0
Cds3 u4_sw n15 150p Rser=2 IC=15.04
Cds4 u7_sw n5 150p Rser=2 IC=4.984
