* J6 includes 40m estimated PCB resistance plus 10m connection per outgoing path
* Rev 10 19 V supply. Board return is 0, adapter return is gin.
* Mean Well GST90A19-P1M sensitivity model. Precharged source and lumped two-wire lead
* Rated current bounds reservoir recharge here. No hiccup, mains or vendor transient model
Vadapter src gin PWL(0 {vs} 260m {vs} 260.1m {vline} 265m {vline} 265.1m {vs})
Bsource src reservoir I=limit(V(src,reservoir)/.035,0,4.74)
Csource reservoir gin 680u Rser=40m IC={vs}
Lcable reservoir jack {cable_l} Rser={cable_r}
RF1 jack fused 16m
L5a lc bus .25u Rser=15m
L5b 0 gin .25u Rser=15m
L6 qout lc 2.2u Rser=15m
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
Bq2 pch hv I=limit(V(pch,hv)/.018,0,8)
Rhv hv gin 100Meg
Chv hv gin 1n
R52 pch uv12 390k
R53 uv12 ov12 8.2k
R54 ov12 gin 22k
* TPS26630 Eq. 5 with independent eFuse and resistor sensitivity factors
.param ilim={18k*efactor/(rset*rscale)}
R55 ilm12 gin {rset*rscale}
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
Bok12 ok12 gin V=if((V(uvok,gin)>.5)&(V(over,gin)<.5)&(V(enable,gin)>2),1,0)
Bss12 gin slew12 I=if(V(ok12,gin)>.5,limit((1.3-V(slew12,gin))*.001,0,{iramp}),-V(slew12,gin)*.001)
Blim hv qout I=limit((min(V(hv,gin),25*V(slew12,gin))-V(qout,gin))/{ron12},0,if(V(ok12,gin)>.5,{ilim},0))
* The ILIM programming network is represented by the equation. IMON is open
* Incremental power loss follows the external load ramp in the loss sensitivity run
Vextra loss_fraction 0 PWL(0 0 251m 0 252m 1)
Bextra bus 0 I={extrap}*V(loss_fraction)/max(4,V(bus))
R15 tp5 u8_uv 82k
R16 u8_uv 0 10k
R17 tp5 u8_ov 113k
R18 u8_ov 0 10k
R19 u8_ilim 0 100k
R26 0 led1_a 10k
R27 0 led2_a 10k
R28 0 led3_a 2k
R29 p3v3_local led4_a 1k
R30 p5v_local led5_a 2k
R31 p12v_local led6_a 10k
R32 p15v_local led7_a 10k
R33 tp5 led8_a 10k
R47 f5 u11_uv 33k
R48 u11_uv u11_ov 5.1k
R49 u11_ov 0 10k
R50 u11_ilm 0 2.2k
C1 bus 0 100u Rser=.60
C52 qout gin {10u*capfactor} Rser=5m
C53 qout gin {10u*capfactor} Rser=5m
C54 lc gin {10u*capfactor} Rser=5m
C55 u8_ss 0 4.7n
C56 tp5 0 100n Rser=10m
C64 bus 0 100u Rser=.60
C67 u11_slew 0 4.7n
C68 p5v_local 0 100n Rser=10m
DLED1 led1_a n15v_local GREEN
DLED2 led2_a n12v_local GREEN
DLED3 led3_a n5v_local GREEN
DLED4 led4_a 0 GREEN
DLED5 led5_a 0 GREEN
DLED6 led6_a 0 GREEN
DLED7 led7_a 0 GREEN
DLED8 led8_a u8_flt RED
.model GREEN D(Ron=50 Roff=1G Vfwd=2.1)
.model RED D(Ron=50 Roff=1G Vfwd=1.8)
.model SCH D(Ron=40m Roff=10Meg Vfwd=.38)
Rref8 u8_ss 0 1T
Rref11 u11_slew 0 1T
Bok8 ok8 0 V=if((V(u8_uv)>1.39)&(V(u8_ov)<1.39),1,0)
Bok11 ok11 0 V=if((V(u11_uv)>1.2)&(V(u11_ov)<1.2),1,0)
Bss8 0 u8_ss I=if(V(ok8)>.5,limit((18-V(u8_ss))*.001,0,4.783u),-V(u8_ss)*.001)
Bss11 0 u11_slew I=if(V(ok11)>.5,limit((6-V(u11_slew))*.001,0,2u),-V(u11_slew)*.001)
BU8 tp5 tp6 I=limit((min(V(tp5),V(u8_ss))-V(tp6))/.090,0,1.05)
BU11 f5 p5v_local I=limit((min(V(f5),V(u11_slew))-V(p5v_local))/.028,0,1.515)
Bflt u8_flt 0 I=if(V(ok8)>.5,V(u8_flt)*1n,V(u8_flt)/26)
R62 0 led9_a 1k
DLED9 led9_a n3v3_local GREEN

* Supply divider for four temperature switches. Thermal state is external.
Daux pch aux SCH
Raux aux tempv 20k
Raux2 tempv gin 3k
Caux tempv gin 400n
Baux tempv gin I=32u*limit(V(tempv,gin),0,1)
* Power-balanced behavioral output stages. Finite response and estimated fixed losses.
.param gain=10

* Bdraw for U3, U4, U5, U6, U17 and U18 includes 45 milliohms winding resistance
* Bdraw for U1, U2, U7 and U13 includes 30 milliohms winding resistance
* U3 p15  L2
Cin3 bus 0 {10u*capfactor} Rser=5m
Cloc3 bus 0 {10.22u*capfactor} Rser=5m
Ren3 bus 0 110.0k
Rfb3 rawp15 0 128.1k
Bstart3 0 ramp3 I=if(V(bus,0)>13.49700,limit((1-V(ramp3))*1,0,250u),-V(ramp3)*.05)
Cramp3 ramp3 0 1u Rpar=1G
Bref3 set3 0 V=min(15.0705882*V(ramp3),max(V(bus)-.25,0)*1+0)
Bctl3 cmd3 0 V=limit((V(set3)-V(rawp15,0))*40,0,1.95)
Rctl3 cmd3 ctrl3 1k
Cctl3 ctrl3 0 5n
Gout3 0 rawp15 ctrl3 0 1
Bdraw3 bus 0 I=(max(V(rawp15,0),0)*V(ctrl3)+0.1562893*(V(ctrl3))**2+V(ramp3)*(0.0975+0.1075*V(ctrl3)))/max(4,V(bus))
Cbank3 rawp15 0 {88u*capfactor} Rser=3m
Rbead3 rawp15 tp5 25m
Cfilter3 tp5 0 {22u*capfactor} Rser=5m
Dclamp3 0 rawp15 SCH
Rpath tp6 p15v_local 25m
Cload3 p15v_local 0 {22u*capfactor} Rser=5m
Ds3 0 p15v_local SCH

* U5 p12  L8
Cin5 bus 0 {10u*capfactor} Rser=5m
Cloc5 bus 0 {10.22u*capfactor} Rser=5m
Ren5 bus 0 92.0k
Rfb5 rawp12 0 97.37k
Bstart5 0 ramp5 I=if(V(bus,0)>11.28840,limit((1-V(ramp5))*1,0,250u),-V(ramp5)*.05)
Cramp5 ramp5 0 1u Rpar=1G
Bref5 set5 0 V=min(11.9963039*V(ramp5),max(V(bus)-.25,0)*1+0)
Bctl5 cmd5 0 V=limit((V(set5)-V(rawp12,0))*40,0,1.95)
Rctl5 cmd5 ctrl5 1k
Cctl5 ctrl5 0 5n
Gout5 0 rawp12 ctrl5 0 1
Bdraw5 bus 0 I=(max(V(rawp12,0),0)*V(ctrl5)+0.1478666*(V(ctrl5))**2+V(ramp5)*(0.0975+0.1075*V(ctrl5)))/max(4,V(bus))
Cbank5 rawp12 0 {88u*capfactor} Rser=3m
Rbead5 rawp12 f12 25m
Cfilter5 f12 0 {22u*capfactor} Rser=5m
Dclamp5 0 rawp12 SCH
RF5x f12 p12v_local 78m
Cload5 p12v_local 0 {22u*capfactor} Rser=5m

* U1 p5  L1
Cin1 bus 0 {10u*capfactor} Rser=5m
Cloc1 bus 0 {10.22u*capfactor} Rser=5m
Ren1 bus 0 62.3k
Rfb1 rawp5 0 83.2k
Bstart1 0 ramp1 I=if(V(bus,0)>7.64421,limit((1-V(ramp1))*1,0,250u),-V(ramp1)*.05)
Cramp1 ramp1 0 1u Rpar=1G
Bref1 set1 0 V=min(4.9920000*V(ramp1),max(V(bus)-.25,0)*1+0)
Bctl1 cmd1 0 V=limit((V(set1)-V(rawp5,0))*40,0,1.95)
Rctl1 cmd1 ctrl1 1k
Cctl1 ctrl1 0 5n
Gout1 0 rawp5 ctrl1 0 1
Bdraw1 bus 0 I=(max(V(rawp5,0),0)*V(ctrl1)+0.1136767*(V(ctrl1))**2+V(ramp1)*(0.0975+0.1075*V(ctrl1)))/max(4,V(bus))
Cbank1 rawp5 0 {66u*capfactor} Rser=3m
Rbead1 rawp5 f5 25m
Cfilter1 f5 0 {22u*capfactor} Rser=5m
Dclamp1 0 rawp5 SCH
Cload1 p5v_local 0 {22u*capfactor} Rser=5m
D13 0 p5v_local TV5
.model TV5 D(Ron=.2 Roff=10Meg Vfwd=.7 Vrev=6.4)

* U2 p3v3  L9
Cin2 bus 0 {10u*capfactor} Rser=5m
Cloc2 bus 0 {10.22u*capfactor} Rser=5m
Ren2 bus 0 50.2k
Rfb2 rawp3v3 0 28.3k
Bstart2 0 ramp2 I=if(V(bus,0)>6.15954,limit((1-V(ramp2))*1,0,250u),-V(ramp2)*.05)
Cramp2 ramp2 0 1u Rpar=1G
Bref2 set2 0 V=min(3.329411765*V(ramp2),max(V(bus)-.25,0)*1+0)
Bctl2 cmd2 0 V=limit((V(set2)-V(rawp3v3,0))*40,0,1.95)
Rctl2 cmd2 ctrl2 1k
Cctl2 ctrl2 0 5n
Gout2 0 rawp3v3 ctrl2 0 1
Bdraw2 bus 0 I=(max(V(rawp3v3,0),0)*V(ctrl2)+0.1092828*(V(ctrl2))**2+V(ramp2)*(0.0975+0.1075*V(ctrl2)))/max(4,V(bus))
Cbank2 rawp3v3 0 {66u*capfactor} Rser=3m
Rbead2 rawp3v3 f33 25m
Cfilter2 f33 0 {22u*capfactor} Rser=5m
Cextra2 f33 0 {22u*capfactor} Rser=5m
Dclamp2 0 rawp3v3 SCH
RF2x f33 p3v3_local 78m
Cload2 p3v3_local 0 {22u*capfactor} Rser=5m

* U13 n3v3  L10
Cin13 bus 0 {10u*capfactor} Rser=5m
Cloc13 bus rawn3v3 {10.22u*capfactor} Rser=5m
Ren13 bus rawn3v3 50.2k
* R123 from GND to FB and R122 from FB to U13 local ground also preload the output
Rfb13 0 rawn3v3 217
Bstart13 0 ramp13 I=if(V(bus,rawn3v3)>6.15954,limit((1-V(ramp13))*1,0,250u),-V(ramp13)*.05)
Cramp13 ramp13 0 1u Rpar=1G
Bref13 set13 0 V=min(3.338461538*V(ramp13),max(V(bus)-.25,0)*0+30)
Bctl13 cmd13 0 V=limit((V(set13)-V(0,rawn3v3))*40,0,1.18)
Rctl13 cmd13 ctrl13 1k
Cctl13 ctrl13 0 5n
Bstage13 rawn3v3 0 I=if(V(ramp13)>.001,V(ctrl13),0)
Bdraw13 bus 0 I=(max(V(0,rawn3v3),0)*V(ctrl13)+0.1078293*(V(ctrl13)*(1+max(V(0,rawn3v3),0)/max(V(bus),4)))**2+V(ramp13)*(0.0975+0.1075*V(ctrl13)))/max(4,V(bus))
Cbank13 0 rawn3v3 {88u*capfactor} Rser=3m
Rbead13 rawn3v3 nf33 25m
Cfilter13 nf33 0 {22u*capfactor} Rser=5m
Cextra13 nf33 0 {22u*capfactor} Rser=5m
Dclamp13 rawn3v3 0 SCH
RF13x nf33 n3v3_local 78m
Cload13 n3v3_local 0 {22u*capfactor} Rser=5m

* U7 n5  L4
Cin7 bus 0 {10u*capfactor} Rser=5m
Cloc7 bus rawn5 {10.22u*capfactor} Rser=5m
Ren7 bus rawn5 62.3k
Rfb7 0 rawn5 83.2k
Bstart7 0 ramp7 I=if(V(bus,rawn5)>7.64421,limit((1-V(ramp7))*1,0,250u),-V(ramp7)*.05)
Cramp7 ramp7 0 1u Rpar=1G
Bref7 set7 0 V=min(4.9920000*V(ramp7),max(V(bus)-.25,0)*0+30)
Bctl7 cmd7 0 V=limit((V(set7)-V(0,rawn5))*40,0,1.18)
Rctl7 cmd7 ctrl7 1k
Cctl7 ctrl7 0 5n
Bstage7 rawn5 0 I=if(V(ramp7)>.001,V(ctrl7),0)
Bdraw7 bus 0 I=(max(V(0,rawn5),0)*V(ctrl7)+0.1107392*(V(ctrl7)*(1+max(V(0,rawn5),0)/max(V(bus),4)))**2+V(ramp7)*(0.0975+0.1075*V(ctrl7)))/max(4,V(bus))
Cbank7 0 rawn5 {88u*capfactor} Rser=3m
Rbead7 rawn5 nf5 25m
Cfilter7 nf5 0 {22u*capfactor} Rser=5m
Dclamp7 rawn5 0 SCH
RF7x nf5 n5v_local 78m
Cload7 n5v_local 0 {22u*capfactor} Rser=5m

* U6 n12  L11
Cin6 bus 0 {10u*capfactor} Rser=5m
Cloc6 bus rawn12 {10.22u*capfactor} Rser=5m
Ren6 bus rawn12 92.0k
Rfb6 0 rawn12 120k
Bstart6 0 ramp6 I=if(V(bus,rawn12)>11.07680,limit((1-V(ramp6))*1,0,158.73u),-V(ramp6)*.05)
Cramp6 ramp6 0 1u Rpar=1G
Bref6 set6 0 V=min(12.0720000*V(ramp6),max(V(bus)-.25,0)*0+30)
Bctl6 cmd6 0 V=limit((V(set6)-V(0,rawn12))*40,0,1.18)
Rctl6 cmd6 ctrl6 1k
Cctl6 ctrl6 0 5n
Bstage6 rawn12 0 I=if(V(ramp6)>.001,V(ctrl6),0)
Bdraw6 bus 0 I=(max(V(0,rawn12),0)*V(ctrl6)+0.1099063*(V(ctrl6)*(1+max(V(0,rawn12),0)/max(V(bus),4)))**2+V(ramp6)*(0.0975+0.1075*V(ctrl6)))/max(4,V(bus))
Cbank6 0 rawn12 {110u*capfactor} Rser=3m
Rbead6 rawn12 nf12 25m
Cfilter6 nf12 0 {22u*capfactor} Rser=5m
Dclamp6 rawn12 0 SCH
RF6x nf12 n12v_local 78m
Cload6 n12v_local 0 {22u*capfactor} Rser=5m

* U4 n15  L3
Cin4 bus 0 {10u*capfactor} Rser=5m
Cloc4 bus rawn15 {10.22u*capfactor} Rser=5m
Ren4 bus rawn15 110.0k
Rfb4 0 rawn15 150.2k
Bstart4 0 ramp4 I=if(V(bus,rawn15)>13.24400,limit((1-V(ramp4))*1,0,158.73u),-V(ramp4)*.05)
Cramp4 ramp4 0 1u Rpar=1G
Bref4 set4 0 V=min(15.1101200*V(ramp4),max(V(bus)-.25,0)*0+30)
Bctl4 cmd4 0 V=limit((V(set4)-V(0,rawn15))*40,0,1.18)
Rctl4 cmd4 ctrl4 1k
Cctl4 ctrl4 0 5n
Bstage4 rawn15 0 I=if(V(ramp4)>.001,V(ctrl4),0)
Bdraw4 bus 0 I=(max(V(0,rawn15),0)*V(ctrl4)+0.1126470*(V(ctrl4)*(1+max(V(0,rawn15),0)/max(V(bus),4)))**2+V(ramp4)*(0.0975+0.1075*V(ctrl4)))/max(4,V(bus))
Cbank4 0 rawn15 {110u*capfactor} Rser=3m
Rbead4 rawn15 nf15 25m
Cfilter4 nf15 0 {22u*capfactor} Rser=5m
Dclamp4 rawn15 0 SCH
RF4x nf15 n15v_local 78m
Cload4 n15v_local 0 {22u*capfactor} Rser=5m

R200 p15v_local p15v_tap 50m
Rw0 p15v_tap p15v_out 20m

R201 p12v_local p12v_tap 50m
Rw1 p12v_tap p12v_out 20m

R202 p5v_local p5v_tap 50m
Rw2 p5v_tap p5v_out 20m

R203 p3v3_local p3v3_tap 50m
Rw3 p3v3_tap p3v3_out 50m

R204 n3v3_local n3v3_tap 50m
Rw4 n3v3_tap n3v3_out 50m

R205 n5v_local n5v_tap 50m
Rw5 n5v_tap n5v_out 20m

R206 n12v_local n12v_tap 50m
Rw6 n12v_tap n12v_out 20m

R207 n15v_local n15v_tap 50m
Rw7 n15v_tap n15v_out 20m

.param logicload=2.6m sensorIq=65u
* Rev 10 separate protection supply, simplified LDO pass path and monitor load
D46 pch auxraw SCH
R250 auxraw drop 47
R251 drop ldoin 47
C247 ldoin gin 800n Rser=10m
B35 ldoin aux5 I=limit(min(V(ldoin,gin)-0.3,5)-V(aux5,gin),0,.15)
Rlogic aux5 gin 1Meg
C248 aux5 gin 14u Rser=5m
Bprotect aux5 gin I={logicload}*limit(V(aux5,gin)/3,0,1)
* MAX811 startup interval. D45 holds U12 shutdown through R236
Breset resetn gin V=if(time>181m,V(aux5,gin),0)
R236 enable block 4.7k
D45 block resetn SCH

* INA214 supply current estimate only. 100 nF per local bypass, 2.6 mA total support budget.
Cpositive aux5 gin 500n
Bpositive aux5 gin I=5*{sensorIq}*limit(V(aux5,gin)/3,0,1)
Bneg0 aux5 n3v3_local I={sensorIq}*limit(V(aux5,n3v3_local)/3,0,1)
Cneg0 aux5 n3v3_local 100n
Bneg1 aux5 n5v_local I={sensorIq}*limit(V(aux5,n5v_local)/3,0,1)
Cneg1 aux5 n5v_local 100n
Bneg2 aux5 n12v_local I={sensorIq}*limit(V(aux5,n12v_local)/3,0,1)
Cneg2 aux5 n12v_local 100n
Bneg3 aux5 n15v_local I={sensorIq}*limit(V(aux5,n15v_local)/3,0,1)
Cneg3 aux5 n15v_local 100n

* OPA333 divider. Buffer quiescent current and comparator support included in logicload
R252 aux5 div 40.2k
R253 div gin 10k
Ezero z gin div gin 1
C249 aux5 gin 100n

* U17 p9  L12
Cin17 bus 0 {10u*capfactor} Rser=5m
Cloc17 bus 0 {10.22u*capfactor} Rser=5m
Ren17 bus 0 92.0k
Rfb17 rawp9 0 150.2k
Bstart17 0 ramp17 I=if(V(bus,0)>11.28840,limit((1-V(ramp17))*1,0,250u),-V(ramp17)*.05)
Cramp17 ramp17 0 1u Rpar=1G
Bref17 set17 0 V=min(9.012*V(ramp17),max(V(bus)-.25,0)*1+0)
Bctl17 cmd17 0 V=limit((V(set17)-V(rawp9,0))*40,0,1.95)
Rctl17 cmd17 ctrl17 1k
Cctl17 ctrl17 0 5n
Gout17 0 rawp9 ctrl17 0 1
Bdraw17 bus 0 I=(max(V(rawp9,0),0)*V(ctrl17)+0.1478666*(V(ctrl17))**2+V(ramp17)*(0.0975+0.1075*V(ctrl17)))/max(4,V(bus))
Cbank17 rawp9 0 {88u*capfactor} Rser=3m
Rbead17 rawp9 f9 25m
Cfilter17 f9 0 {22u*capfactor} Rser=5m
Dclamp17 0 rawp9 SCH
RF17x f9 p9v_local 78m
Cload17 p9v_local 0 {22u*capfactor} Rser=5m

* U18 n9  L13
Cin18 bus 0 {10u*capfactor} Rser=5m
Cloc18 bus rawn9 {10.22u*capfactor} Rser=5m
Ren18 bus rawn9 92k
Rfb18 0 rawn9 150.2k
Bstart18 0 ramp18 I=if(V(bus,rawn9)>11.28840,limit((1-V(ramp18))*1,0,250u),-V(ramp18)*.05)
Cramp18 ramp18 0 1u Rpar=1G
Bref18 set18 0 V=min(9.012*V(ramp18),max(V(bus)-.25,0)*0+30)
Bctl18 cmd18 0 V=limit((V(set18)-V(0,rawn9))*40,0,1.18)
Rctl18 cmd18 ctrl18 1k
Cctl18 ctrl18 0 5n
Bstage18 rawn9 0 I=if(V(ramp18)>.001,V(ctrl18),0)
Bdraw18 bus 0 I=(max(V(0,rawn9),0)*V(ctrl18)+0.1480000*(V(ctrl18)*(1+max(V(0,rawn9),0)/max(V(bus),4)))**2+V(ramp18)*(0.0975+0.1075*V(ctrl18)))/max(4,V(bus))
Cbank18 0 rawn9 {88u*capfactor} Rser=3m
Rbead18 rawn9 nf9 25m
Cfilter18 nf9 0 {22u*capfactor} Rser=5m
Dclamp18 rawn9 0 SCH
RF18x nf9 n9v_local 78m
Cload18 n9v_local 0 {22u*capfactor} Rser=5m

R64 p9v_local led20_a 10k
R65 0 led21_a 10k
DLED20 led20_a 0 GREEN
DLED21 led21_a n9v_local GREEN
R208 p9v_local p9v_tap 50m
Rw8 p9v_tap p9v_out 20m
R209 n9v_local n9v_tap 50m
Rw9 n9v_tap n9v_out 20m
Bneg4 aux5 n9v_local I={sensorIq}*limit(V(aux5,n9v_local)/3,0,1)
Cneg4 aux5 n9v_local 100n
