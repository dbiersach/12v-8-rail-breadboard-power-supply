* Rev B from the KiCad XML nets. TST numbers are the physical post IDs.
* P2 pin 4 and 7 are sense only. P3 has four separate return contacts.
R_P2_1 n15v_out tst9 {contact}
R_P2_2 n12v_out tst8 {contact}
R_P2_3 n5v_out tst7 {contact}
R_P2_4 0 tst6 {contact}
R_P2_5 p3v3_out tst5 {contact}
R_P2_6 p5v_out tst4 {contact}
R_P2_7 0 tst3 {contact}
R_P2_8 p12v_out tst2 {contact}
R_P2_9 p15v_out tst1 {contact}
R_P3_1 0 tst10 {contact}
R_P3_2 0 tst10 {contact}
R_P3_3 0 tst10 {contact}
R_P3_4 0 tst10 {contact}
V_S1 sel1 0 PWL(0 0 {t1} 0 {t1+2u} 1)
S1 tst1 tst11 sel1 0 contact_sw
V_S2 sel2 0 PWL(0 0 {t2} 0 {t2+2u} 1)
S2 tst1 tst12 sel2 0 contact_sw
V_S3 sel3 0 PWL(0 0 {t3} 0 {t3+2u} 1)
S3 tst2 tst13 sel3 0 contact_sw
V_S4 sel4 0 PWL(0 0 {t4} 0 {t4+2u} 1)
S4 tst4 tst14 sel4 0 contact_sw
V_S5 sel5 0 PWL(0 0 {t5} 0 {t5+2u} 1)
S5 tst4 tst15 sel5 0 contact_sw
V_S6 sel6 0 PWL(0 0 {t6} 0 {t6+2u} 1)
S6 tst5 tst16 sel6 0 contact_sw
V_S7 sel7 0 PWL(0 0 {t7} 0 {t7+2u} 1)
S7 tst7 tst17 sel7 0 contact_sw
V_S8 sel8 0 PWL(0 0 {t8} 0 {t8+2u} 1)
S8 tst7 tst18 sel8 0 contact_sw
V_S9 sel9 0 PWL(0 0 {t9} 0 {t9+2u} 1)
S9 tst8 tst19 sel9 0 contact_sw
V_S10 sel10 0 PWL(0 0 {t10} 0 {t10+2u} 1)
S10 tst9 tst20 sel10 0 contact_sw
V_S11 sel11 0 PWL(0 0 {t11} 0 {t11+2u} 1)
S11 tst9 tst21 sel11 0 contact_sw
RT1 tst11 tst10 100
RT2 tst11 tst10 100
RT3 tst12 trim16 100
RT4 tst13 tst10 150
RT5 tst14 tst10 22
RT6 tst15 tst10 47
RT7 tst15 trim18 47
RT8 tst16 tst10 22
RT9 tst17 tst10 22
RT10 tst18 tst10 47
RT11 tst18 trim19 47
RT12 tst19 tst10 150
RT13 tst20 tst10 100
RT14 tst20 tst10 100
RT15 tst21 trim17 100
RT16 trim16 tst10 10
RT17 trim17 tst10 10
RT18 trim18 tst10 10
RT19 trim19 tst10 10
.model contact_sw SW(Ron={swres} Roff=1G Vt=.5 Vh=.01)
