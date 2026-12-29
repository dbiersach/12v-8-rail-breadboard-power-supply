* Rev 6 19 V supply. Board return is 0, adapter return is gin.
* Precharged adapter capacitor and lumped two-wire lead.
Vadapter src gin PWL(0 {vs} 80m {vs} 80.1m {vline} 85m {vline} 85.1m {vs})
Bsource src reservoir I=limit(V(src,reservoir)/.035,0,3.42)
Csource reservoir gin 680u Rser=40m IC={vs}
Lcable reservoir jack {cable_l} Rser={cable_r}
RF1 jack fused 60m
RF3 fn15 n15v_out 80m
RF4 fn5 n5v_out 130m
L5a lc bus .25u Rser=15m
L5b 0 gin .25u Rser=15m
L6 qout lc 2.2u Rser=10m
* Simplified TVS knee and estimated junction capacitance
D2 fused tvmid TV22
D2b gin tvmid TV22
.model TV22 D(Ron=.22 Roff=100Meg Vfwd=.6 Vrev=23.8)
Ctv fused gin 1n Rser=.15
* L7 carries DC. R56 damps L7 and R57 isolates C70 from fast edges.
L7 fused pch {inputL} Rser={inputDCR}
R56 fused pch {pulseR}
R57 pch damp {damping}
C70 damp gin {10u*capfactor} Rser=5m
C61 pch gin {localC} Rser=8m
* Q2 and Q3 gate action collapses into one forward-only switch.
Bq2 pch hv I=limit(V(pch,hv)/.035,0,8)
Rhv hv gin 100Meg
Chv hv gin 1n
R52 pch uv12 390k
R53 uv12 ov12 8.2k
R54 ov12 gin 22k
R55 ilm12 gin 6.04k
C69 slew12 gin {cramp}
Rbleed slew12 gin 1G
D15 gin qout SCH
* Internal SHDN pull-up estimate. Command grounds SHDN in OFF.
Bpull gin enable I=if(V(pch,gin)>4,limit((2.7-V(enable,gin))*.001,0,10u),0)
C74 enable gin 100n
R59 enable ctl 1k
Vcmd cmd gin PULSE(1 0 {swdelay} 1u 1u 1 2)
Ssw1 ctl gin cmd gin SWIN
.model SWIN SW(Ron=50m Roff=1G Vt=.5 Vh=.01)
Vlogic logic gin 1
Suv logic uvok uv12 gin UVH
Ruv uvok gin 10k
Sov logic over ov12 gin UVH
Rov over gin 10k
.model UVH SW(Ron=1 Roff=1G Vt=1.161 Vh=.039)
Bok12 ok12 gin V=if((V(uvok,gin)>.5)&(V(over,gin)<.5)&(V(enable,gin)>1),1,0)
Bss12 gin slew12 I=if(V(ok12,gin)>.5,limit((1.3-V(slew12,gin))*.001,0,{iramp}),-V(slew12,gin)*.001)
Blim hv qout I=limit((min(V(hv,gin),25*V(slew12,gin))-V(qout,gin))/.050,0,if(V(ok12,gin)>.5,{ilim},0))
Bimon gin ilm12 I=I(Blim)*.000333
C71 u7_en n5 100n
C72 u4_en n15 {cen}
Bbias4 n15 u4_en I=if(V(bus,n15)>4.3,if(V(u4_en,n15)>1.2,{ibias+3.4u},{ibias}),0)
Bbias7 n5 u7_en I=if(V(bus,n5)>4.3,if(V(u7_en,n5)>1.2,{ibias+3.4u},{ibias}),0)
Dcl4 n15 u4_en ENCL
.model ENCL D(Ron=10 Roff=1G Vfwd=.6 Vrev=5.8)
* Fitted resistors (including dividers, compensation and LED loads)
R1 p5 u1_fb 75k
R2 u1_fb 0 10k
R3 tp5 u3_fb 243k
R4 u3_fb 0 10k
R5 bus u3_en 240k
R6 u3_en 0 22k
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
R19 u8_ilim 0 100k
R26 0 led1_a 10k
R27 0 led2_a 10k
R28 0 led3_a 2k
R29 p3v3_out led4_a 1k
R30 p5v_out led5_a 2k
R31 p12v_out led6_a 10k
R32 p15v_out led7_a 10k
R33 tp5 led8_a 10k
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
C1 bus 0 100u Rser=.60
C2 bus 0 {10u*capfactor} Rser=5m
C3 bus 0 {10u*capfactor} Rser=5m
C5 bus 0 100n Rser=10m
C6 p5 u1_fb 100p
C7 p5 0 {22u*capfactor} Rser=5m
C8 p5 0 {22u*capfactor} Rser=5m
C9 f5 0 {22u*capfactor} Rser=5m
C10 f5 0 100n Rser=10m
C11 p5 0 {4.7u*capfactor} Rser=5m
C12 p3v3_out 0 {10u*capfactor} Rser=5m
C13 p3v3_out 0 100n Rser=10m
C14 bus 0 {10u*capfactor} Rser=5m
C15 bus 0 {10u*capfactor} Rser=5m

C17 tp5 u3_fb 22p
C18 bus 0 100n

C20 tp5 0 {22u*capfactor} Rser=5m
C21 tp5 0 {22u*capfactor} Rser=5m
C22 p15v_out 0 {22u*capfactor} Rser=5m
C23 p15v_out 0 100n Rser=10m
C24 tp6 0 {22u*capfactor} Rser=5m
C25 p12v_out 0 {22u*capfactor} Rser=5m
C26 p12v_out 0 100n Rser=10m
C27 bus n15 {10u*capfactor} Rser=5m
C28 bus n15 {10u*capfactor} Rser=5m
C29 bus 0 {10u*capfactor} Rser=5m
C31 u4_cz n15 22n
C32 u4_comp n15 100p
C33 0 n15 220u Rser=.028
C34 0 n15 {22u*capfactor} Rser=5m
C35 0 n15 {22u*capfactor} Rser=5m
C36 0 fn15 {22u*capfactor} Rser=5m
C37 0 fn15 100n Rser=10m
C38 0 n15 {22u*capfactor} Rser=5m
C39 0 n12v_out {22u*capfactor} Rser=5m
C40 0 n12v_out 100n Rser=10m
C41 bus n5 {10u*capfactor} Rser=5m
C42 bus n5 {10u*capfactor} Rser=5m
C43 bus 0 {10u*capfactor} Rser=5m
C45 u7_cz n5 22n
C46 u7_comp n5 100p
C47 0 n5 220u Rser=.028
C48 0 n5 {22u*capfactor} Rser=5m
C49 0 n5 {22u*capfactor} Rser=5m
C50 0 fn5 {22u*capfactor} Rser=5m
C51 0 fn5 100n Rser=10m
C52 qout gin {10u*capfactor} Rser=5m
C53 qout gin {10u*capfactor} Rser=5m
C54 lc gin {10u*capfactor} Rser=5m
C55 u8_ss 0 4.7n
C56 tp5 0 100n Rser=10m
C62 p5v_out 0 {22u*capfactor} Rser=5m
C63 p3v3_out 0 {22u*capfactor} Rser=5m
C64 bus 0 100u Rser=.60
C65 bus n15 100n Rser=10m
C66 bus n5 100n Rser=10m
C67 u11_slew 0 4.7n
C68 p5v_out 0 100n Rser=10m
LFB1 p5 f5 .30u Rser=40m Rpar=200
LFB2 tp6 p15v_out .30u Rser=40m Rpar=200
LFB3 n15 fn15 .30u Rser=40m Rpar=200
LFB4 n5 fn5 .30u Rser=40m Rpar=200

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
.model SCH D(Ron=40m Roff=10Meg Vfwd=.38)
.model TV5 D(Ron=.25 Roff=100Meg Vfwd=.8 Vrev=6.6)
* Power inductors. Sense elements are ideal, series zero-volt meters.
L1 u1_sw i1s 10u Rser=65m
V1s i1s p5 0
L2 u3_sw i2s 10u Rser=54m
V2s i2s tp5 0
L3 u4_sw i3s 10u Rser=54m
V3s i3s 0 0
L4 u7_sw i4s 10u Rser=54m
V4s i4s 0 0
H1sense i1 0 V1s 1
H2sense i2 0 V2s 1
H3sense i3 0 V3s 1
H4sense i4 0 V4s 1
* U1 compensation is an estimate. Its low-side device uses diode emulation.
Ru1c u1_comp u1_cz 28k
Cu1c u1_cz 0 2.2n
Cu1p u1_comp 0 33p
Dlow 0 u1_sw DL
.model DL D(Ron=40m Roff=10Meg Vfwd=.01)
* Normalized (0 to 1 V) soft start ramps. U4 EN current estimate.
Rref1 ss1 0 1T
Rref4 ss4 0 1T
Rref7 ss7 0 1T
Rref3 u3_ss 0 1T
Rref8 u8_ss 0 1T
Rref11 u11_slew 0 1T
Cstart1 ss1 0 1n
Cstart4 ss4 0 1n
Cstart7 ss7 0 1n
Bstart1 0 ss1 I=if(V(u1_en)>1.215,limit((1-V(ss1))*1m,0,.2u),-V(ss1)*.001)
Bstart3 0 u3_ss I=if(V(u3_en)>1.215,limit((1-V(u3_ss))*1m,0,.2u),-V(u3_ss)*.001)
Bstart4 0 ss4 I=if((V(bus,n15)>4.3)&(V(u4_en,n15)>1.2),limit((1-V(ss4))*1m,0,.473u),-V(ss4)*.001)
Bstart7 0 ss7 I=if(V(u7_en,n5)>1.2,limit((1-V(ss7))*1m,0,.473u),-V(ss7)*.001)
* Switch terminals, FB, local return, COMP, inductor current, soft start
XU1 bus u1_sw u1_fb 0 u1_comp i1 ss1 PWM fs=400k ronx=.085 vrf=.596 gm=240u gp=8 sl=.30Meg pk=5 dm=.95 ph=.3u
XU3 bus u3_sw u3_fb 0 u3_comp i2 u3_ss PWM fs=400k ronx=.085 vrf=.596 gm=240u gp=8 sl=.9Meg pk=5 dm=.95 ph=0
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
A1 s r 0 0 0 0 q 0 SRFLOP Trise=5n
S1 a b q 0 SWM
.model SWM SW(Ron={ronx} Roff=10Meg Vt=.5 Vh=-.3)
.ends PWM
* Output switches: ramp to a voltage ceiling, then operate as resistances
* with unidirectional, current-limited transfer. No latch, retry or foldback.
Bok8 ok8 0 V=if((V(u8_uv)>1.39)&(V(u8_ov)<1.39),1,0)
Bok11 ok11 0 V=if((V(u11_uv)>1.2)&(V(u11_ov)<1.2),1,0)
Bss8 0 u8_ss I=if(V(ok8)>.5,limit((18-V(u8_ss))*.001,0,4.783u),-V(u8_ss)*.001)
Bss11 0 u11_slew I=if(V(ok11)>.5,limit((6-V(u11_slew))*.001,0,2u),-V(u11_slew)*.001)
BU8 tp5 tp6 I=limit((min(V(tp5),V(u8_ss))-V(tp6))/.090,0,1.35)
BU11 f5 p5v_out I=limit((min(V(f5),V(u11_slew))-V(p5v_out))/.028,0,1.515)
Bflt u8_flt 0 I=if(V(ok8)>.5,V(u8_flt)*1n,V(u8_flt)/26)
* Linear pass currents are drawn from parent rails. Assumed simple dropout and Rout.
BU2 p5 p3v3_out I=limit((min(V(p5)-.35,3.3)-V(p3v3_out))/.05,0,1.2)
BU5 tp6 p12v_out I=limit((min(V(tp6)-.4,12)-V(p12v_out))/.04,0,1)
BU6 n12v_out n15 I=limit((min(-V(n15)-.4,11.985)+V(n12v_out))/.04,0,1)
* Estimated ground currents at operating voltage
Biq5 tp6 0 I=.005*limit(V(tp6)/10,0,1)
Biq6 0 n15 I=.004*limit(-V(n15)/10,0,1)
Biq2 p5 0 I=.0005*limit(V(p5)/3,0,1)

Dlow3 0 u3_sw DL
Ru3c u3_comp u3_cz 28k
Cu3c u3_cz 0 2.2n
Cu3p u3_comp 0 33p
Cstart3 u3_ss 0 1n
C81 tp6 0 {22u*capfactor} Rser=5m
C82 p12v_out 0 {22u*capfactor} Rser=5m
C84 0 n15 {22u*capfactor} Rser=5m
C85 0 n12v_out {22u*capfactor} Rser=5m
C75 0 n5v_out {22u*capfactor} Rser=5m
C76 0 n3v3_out {22u*capfactor} Rser=5m
C79 0 n3v3_out {22u*capfactor} Rser=5m
BU13 n3v3_out n5v_out I=limit((min(-V(n5v_out)-.4,3.2665)+V(n3v3_out))/.04,0,1)
Biq13 0 n5v_out I=.004*limit(-V(n5v_out)/3,0,1)
R60 n3v3_out negfb 17.8k
R61 negfb 0 10k
R63 n12v_out mid 82k
R64 mid u6fb 10k
R65 u6fb 0 10k
C78 n3v3_out negfb 10n
C87 n12v_out u6fb 10n
R62 0 led9_a 1k
DLED9 led9_a n3v3_out GREEN
