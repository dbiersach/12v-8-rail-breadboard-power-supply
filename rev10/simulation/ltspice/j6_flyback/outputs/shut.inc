* Rev 10 engineering approximation for the LMR51420XF, enabled FPWM only
* The current command uses 1 V per ampere. Gains and ramp are assumptions
Vclock clk 0 PULSE(0 1 0 1n 1n 20n 2u)
Vramp slope 0 PULSE(0 1.3 0 1998n 2n 0 2u)
Vref reference 0 0.6
Gerror 0 integral reference fb {300u*gain}
Cerror integral 0 1n ic=0.6
Rleak integral 0 1G
Bcommand cmd 0 V=limit(V(integral)+60*gain*V(reference,fb),-1,3)
Btrip trip 0 V=if(V(clk)<0.5 & I(Lcoil)+V(slope)>V(cmd),1,0) tripdv=0.5 tripdt=200p
Alatch clk trip 0 0 0 nq q 0 SRFLOP Td=2n Trise=2n Tfall=2n
Bhi gh 0 V=if(V(stop)>.5,0,V(q))
Blo gl 0 V=if(V(stop)>.5,0,V(nq))
Shigh bus sw gh 0 upper
Slow sw 0 gl 0 lower
.model upper SW(Ron=120m Roff=100Meg Vt=0.6 Vh=-0.05)
.model lower SW(Ron=70m Roff=100Meg Vt=0.6 Vh=-0.05)
Dhigh sw bus body
Dlow 0 sw body
.model body D(Ron=50m Roff=100Meg Vfwd=0.65)
