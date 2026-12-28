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
* Q1 P-channel fit and SW1 ON, Q2 approximation
M_Q1 qout q1_g tp1 tp1 PM
.model PM VDMOS(pchan Vto=-2.2 Kp=40 Rd=9m Rs=5m Cgs=3n Cgdmax=1n Cgdmin=.2n Cjo=.3n mtriode=1)
R_SW1 q1_swg u9_k 50m
Q_Q2 q1_g q2_b tp1 PN
.model PN PNP(Is=1e-14 Bf=100 Cje=10p Cjc=8p Tf=.4n Tr=50n)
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
C16 u3_cz 0 100n IC=1.09
C17 u3_comp 0 100p IC=1.09
C18 u3_ss 0 100n IC=1.8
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
C31 u4_cz n15 22n IC=0.74
C32 u4_comp n15 100p IC=0.74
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
C45 u7_cz n5 22n IC=0.68
C46 u7_comp n5 100p IC=0.68
C47 0 n5 220u Rser=.028 IC=4.984
C48 0 n5 {22u*capfactor} Rser=5m IC=4.984
C49 0 n5 {22u*capfactor} Rser=5m IC=4.984
C50 0 fn5 {22u*capfactor} Rser=5m IC=4.984
C51 0 fn5 100n Rser=10m IC=4.984
C52 tp1 gin {10u*capfactor} Rser=5m IC=11.61
C53 qout gin {10u*capfactor} Rser=5m IC=11.61
C54 lc gin {10u*capfactor} Rser=5m IC=11.61
C55 u8_ss 0 4.7n IC=5.49
C56 tp5 0 100n Rser=10m IC=15.117
C61 tp1 q1_g 1u IC=8.6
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
.model SCH D(Ron=40m Roff=10Meg Vfwd=.38 epsilon=.03)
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
* Bootstrap capacitors and manufacturers' pin maps
C4 boot1 u1_sw 100n Rser=10m IC=5
C30 boot4 u4_sw 100n Rser=10m IC=5
C44 boot7 u7_sw 100n Rser=10m IC=5
XU1 boot1 u1_en u1_sw bus u1_fb 0 tiTPS54302
XU3 u3_sw bus u3_ss u3_freq u3_fb u3_comp 0 tiTPS55340
XU4 boot4 u4_comp u4_en u4_fb u4_rt u4_sw bus n15 tiTPS54560
XU7 boot7 u7_comp u7_en u7_fb u7_rt u7_sw bus n5 tiTPS54560
XU8 u8_uv u8_flt u8_ilim tp6 u8_ov u8_ss tp5 0 tiTPS25921A
XU9 u9_k u9_r gin tiATL431A
XU10 u10_k u10_r gin tiATL431A
* Retained approximations for U11 and the three linear stages
Bok11 ok11 0 V=if((V(u11_uv)>1.2)&(V(u11_ov)<1.2),1,0)
Bss11 0 u11_slew I=if(V(ok11)>.5,limit((6-V(u11_slew))*.001,0,2u),-V(u11_slew)*.001)
BU11 f5 p5v_out I=limit((min(V(f5),V(u11_slew))-V(p5v_out))/.028,0,1.515)
BU2 p5 p3v3_out I=limit((min(V(p5)-.35,3.3)-V(p3v3_out))/.05,0,1.2)
BU5 tp6 p12v_out I=limit((min(V(tp6)-2,12)-V(p12v_out))/.10,0,.5)
BU6 n12v_out n15 I=limit((min(-V(n15)-2,12)+V(n12v_out))/.10,0,.5)
Biq5 tp6 0 I=.005*limit(V(tp6)/10,0,1)
Biq6 0 n15 I=.004*limit(-V(n15)/10,0,1)
Biq2 p5 0 I=.0005*limit(V(p5)/3,0,1)
* TI TPS54302
.subckt tiTPS54302 boot en sw vin fb refpin
.include private/SLVMBL9.lib
Xcore boot en refpin sw vin fb TPS54302_TRANS STEADY_STATE=1
.ends tiTPS54302
* TI TPS55340
.subckt tiTPS55340 sw vin soft freq fb comp refpin
.include private/SLVMD92.lib
Xcore sw sw refpin sw vin vin soft refpin refpin refpin refpin refpin refpin refpin freq fb comp TPS55340_TRANS SS=1
.ends tiTPS55340
* TI TPS54560
.subckt tiTPS54560 boot comp en fb rt sw vin refpin
.include private/limited.lib
E0 u0 0 boot refpin 1
V0 u0 m0 0
F0 boot refpin V0 1
E1 u1 0 comp refpin 1
V1 u1 m1 0
F1 comp refpin V1 1
E2 u2 0 en refpin 1
V2 u2 m2 0
F2 en refpin V2 1
E3 u3 0 fb refpin 1
V3 u3 m3 0
F3 fb refpin V3 1
E4 u4 0 rt refpin 1
V4 u4 m4 0
F4 rt refpin V4 1
E5 u5 0 sw refpin 1
V5 u5 m5 0
F5 sw refpin V5 1
E6 u6 0 vin refpin 1
V6 u6 m6 0
F6 vin refpin V6 1
Xcore m0 m1 m2 m3 0 m4 m5 m6 0 TPS54560_TRANS FAST=1
.ends tiTPS54560
* TI TPS25921A
.subckt tiTPS25921A en flt ilim out ovp ss vin refpin
.include private/SLVMAE6.lib
Xcore en flt refpin ilim out ovp ss vin TPS25921A_TRANS
.ends tiTPS25921A
* TI ATL431A
.subckt tiATL431A kat sense refpin
.include private/SLVMBJ2.lib
E0 u0 0 kat refpin 1
V0 u0 m0 0
F0 kat refpin V0 1
E1 u1 0 sense refpin 1
V1 u1 m1 0
F1 sense refpin V1 1
Xcore m0 m1 0 ATL431A_TRANS
.ends tiATL431A
* DC paths for otherwise isolated nodes
Rref11 u11_slew 0 1T
Rboot4 boot4 n15 1T
Rboot7 boot7 n5 1T
Ren4 u4_en n15 1T
Rcmp4 u4_comp n15 1T
Rcmp7 u7_comp n5 1T
.ic V(xu8:xcore:swEn_pre)=1 V(xu8:xcore:u2_min_ramp)=5.49
.ic V(xu8:xcore:u2_n16677142)=1 V(xu8:xcore:u1_n14544765)=1
.ic V(xu8:xcore:x_u2_u9:meas)=1 V(xu8:xcore:u2_began_rise)=1
.ic V(xu8:xcore:u2_n16694344)=1
Cen1 u1_en 0 5p
Cen7 u7_en n5 5p
Cen4 u4_en n15 5p
Csw1 u1_sw 0 100p Rser=2
Csw3 u3_sw 0 100p Rser=2
Csw4 u4_sw n15 100p Rser=2 IC=15.04
Csw7 u7_sw n5 100p Rser=2 IC=4.984
