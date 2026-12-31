* Rev 10 LM76003 operating point sweep. Use watts24 and watts48 from loss.inc
* Figure 31, 12 V automatic mode, 500 kHz. Table axes are A and W
.func auto24(a) table(a,.001,.003984,.002,.004464,.003,.005582,.005,.007926,.01,.014703,.02,.029514,.05,.066747,.07,.094365,.09,.128351,.1,.13192,.2,.28339,.3,.29986,.4,.33964,.5,.393018,.6,.41691,.7,.437531,.8,.462523,.9,.490983,1,.517713,1.25,.599572)
.func auto48(a) table(a,.001,.004938,.002,.006850,.003,.009149,.005,.013813,.01,.022245,.02,.049077,.05,.126958,.07,.28996,.09,.439095,.1,.393155,.2,.620353,.3,.486198,.4,.730621,.5,.598612,.6,.711398,.7,.878736,.8,.918838,.9,.955986,1,.999532,1.25,1.10721)
.func mix(u,v,s) u+(v-u)*limit((s-24)/24,0,1)
.func curve(a,s) if({automatic},mix(auto24(a),auto48(a),s),mix(watts24(a),watts48(a),s))
.func ripple(v,o) v*o/max(v+o,4)/7.5
.func coil(v,o,i) i*(1+o/max(v,4))
* Frequency sensitivity for forced PWM. 0.115 ohm includes the winding
.func cond(a,d) .115*(a*a+d*d/12)
.func scaled(w,a,d) {ratio}*(w-cond(a,d))+cond(a,d/{ratio})
.func bias_i(i) .007*{ratio}*if({automatic},limit(4*i,.02,1),1)
.func external(o) {feed}*limit((o-3.25)/.1,0,1)
.func supply_loss(v,o,i) bias_i(i)*((1-external(o))*(v+o)-12/.94)
.func diss(v,o,i,a) if({ideal},.0001+.045*a*a,scaled(curve(a,v+o),a,ripple(v,o))+supply_loss(v,o,i))
.func draw(v,o,i,r) (o*i+r*diss(v,o,i,coil(v,o,i)))/max(v,4)
Bdraw4 bus 0 I=draw(V(bus),max(-V(rawn15),0),V(ctrl4),V(ramp4))
Bdraw6 bus 0 I=draw(V(bus),max(-V(rawn12),0),V(ctrl6),V(ramp6))
* Board GND is the positive output with respect to each negative reservoir
Bfeed4 0 rawn15 I=external(-V(rawn15))*bias_i(V(ctrl4))*V(ramp4)
Bfeed6 0 rawn12 I=external(-V(rawn12))*bias_i(V(ctrl6))*V(ramp6)
