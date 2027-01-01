* Rev 10 U2 +3.3 V base with converter ground at zero | routed
Vbus src 0 19
Dsource src bus isolated
.model isolated D(Ron=50m Roff=1G Vfwd=0)
Cbulk bus 0 200u ic=19 Rser=0.30
Cin bus 0 5.0u Rser=5m ic=19
Cloc bus 0 5.11u Rser=5m ic=19
Rtop g fb 23200
Rbottom fb 0 5100
Ren bus en 40.2k
Rlow en 0 10k
.param gain=1
.include ../../../../switching/peak_pwm.inc
Lcoil sw g 10u Rser=30m
Cbank g 0 33.0u Rser=3m ic=3.329411764705882
Lbead g filt 350n Rser=25m
Cfilter filt 0 11.0u Rser=5m ic=3.329411764705882
Csecond filt 0 11.0u Rser=5m ic=3.329411764705882
Rprotection filt local 78m

Cload local 0 11.0u Rser=5m ic=3.329411764705882
Rled local led 1000
Dled led 0 green
.model green D(Ron=50 Roff=1G Vfwd=2.1)
Rshunt local tap 50m
Rcontact tap out 50m
