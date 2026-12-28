"""Run with Python 3.10+ after KiCad plots and reports are generated. Checks this release only."""
import os,sys
from pathlib import Path
if not __debug__: raise SystemExit("Run without -O to enable checks")
os.chdir(Path(__file__).resolve().parents[1])
import re,csv,math,zipfile,hashlib,collections
from pathlib import Path
def file(g):return next(Path('.').glob(g))
def rows(g):return list(csv.DictReader(file(g).open(encoding='utf-8-sig')))
p=file("kicad/*pcb").read_text(encoding='utf-8')
def field(b,f):
 q=re.search(r'\('+f+r' "([^"]*)"',b)
 if q:return q[1]
 m=re.search(r'\('+f+r' "?([^"\)\n]*)',b)
 return m[1] if m else ''
def nums(b,f):return tuple(map(float,field(b,f).split()))
def blocks(s,f,n=1):return [x.split('\n'+'\t'*n+')')[0] for x in s.split('\n'+'\t'*n+'('+f)[1:]]
parts={}; pads={}; nets=collections.defaultdict(list); pos={}; seg=collections.defaultdict(list); vias=collections.defaultdict(list)
for b in blocks(p,'footprint '):
 r=field(b,'property "Reference"');parts[r]=b
 x,y,*a=nums(b,'at');a=(a or [0])[0];pos[r]=(round(x-30,4),round(102-y,4),a)
 for pa in blocks(b,'pad ',2):
  i=pa.split('"')[1];net=field(pa,'net');u,v,*an=nums(pa,'at');c=math.cos(math.radians(a));s=math.sin(math.radians(a))
  X,Y=round(x-30+u*c+v*s,4),round(102-y+u*s-v*c,4)
  if i:pads[r,i]=(net,X,Y);nets[net].append((r,i))
for b in blocks(p,'segment\n'):
 seg[field(b,'net')].append((nums(b,'start'),nums(b,'end'),nums(b,'width')[0],field(b,'layer')))
for b in blocks(p,'via\n'):vias[field(b,'net')].append(nums(b,'at'))
bom=rows('jlcpcb/*bom.csv');cpl={z['Designator']:z for z in rows('jlcpcb/*cpl.csv')}

def check(ok,msg):
 if not ok: raise ValueError(msg)
 print('PASS',msg)
fitted={r for r,b in parts.items() if not any(x in field(b,'attr') for x in ['dnp','board_only'])}
refs=[r for row in bom for r in row['Designator'].split(',')]
check(len(refs)==len(set(refs))==len(rows('jlcpcb/*cpl.csv'))==163 and set(refs)==set(cpl)==fitted,'163 unique fitted references in BOM, CPL and PCB')
check(len(bom)==58 and len(set(q['LCSC Part #'] for q in bom))==58 and all(len(q['Designator'].split(','))==int(q['Quantity']) and q['Manufacturer Part'] for q in bom),'58 distinct order codes and line quantities')
for q in bom:
 for r in q['Designator'].split(','):
  assert q['Comment']==field(parts[r],'property "Value"') and q['LCSC Part #']==field(parts[r],'property "LCSC"') and q['Footprint']==parts[r].split('"')[1].split(':')[-1],r
print('PASS all fitted PCB values, footprint names and LCSC fields match BOM')
raw={v['Ref']:v for v in rows('verification/placement-kicad.csv')}
check(set(raw)==fitted,'independent KiCad position export contains the same reference set')
shift={'J1':(-3,-2.325),'J2':(0,10.16),'J3':(0,3.81),'SW1':(0,-2),'U5':(-1.35,0),'U6':(-1.35,0)}
rot={'J2':-90,'J3':-90,'U3':-90,**{'LED'+str(i):180 for i in range(1,8)}}
for r,v in cpl.items():
 x,y,a=pos[r]; m=raw[r]; dx,dy=shift.get(r,(0,0))
 assert abs(x-float(m['PosX']))+abs(y-float(m['PosY']))<.0006 and (float(m['Rot'])-a)%360==0 and m['Side']=='top',r
 assert abs(x+dx-float(v['Mid X'][:-2]))+abs(y+dy-float(v['Mid Y'][:-2]))<.0006 and (float(v['Rotation'])-a-rot.get(r,0))%360==0 and v['Layer']=='Top',r
print('PASS coordinates and angles per declared 6 origin and 10 rotation offsets. JLC library rotations require preview.')
net=file('*kicad-netlist.net').read_text(encoding='utf-8')
N={(r,i):field(b,'name') for b in blocks(net,'net\n',2) for r,i in re.findall(r'\(ref "(.*?)"\)\s+\(pin "(.*?)"\)',b)}
check(len(N)==428 and N=={k:v[0] for k,v in pads.items()},'428 numbered pin assignments match schematic netlist and PCB')
G={};n=None;k=None
for l in file('gerbers/*F_Cu*').read_text().splitlines():
 if l.startswith('%TD'):n=k=None
 if l.startswith('%TO.P,'):k=tuple(l[6:].split('*')[0].split(',')[:2])
 if l.startswith('%TO.N,'):n=l[6:].split('*')[0]
 if l.endswith('D03*') and k and k[1]:G[k]=n
check(G==N,'428 front copper X2 net assignments agree')
check([N['J2',str(i)] for i in range(1,10)]==['-15V_OUT','-12V_OUT','-5V_OUT','GND','+3V3_OUT','+5V_OUT','GND','+12V_OUT','+15V_OUT'],'J2 pin order and grounds')
for r,ns in dict(D14=['+12V_D','Q1_G'],C64=['+12V_D','GND_IN'],R45=['+12V_OUT','GND'],R46=['GND','-12V_OUT'],C65=['+12V_BUS','-15V_PRE'],C66=['+12V_BUS','-5V_PRE'],L5=['+12V_LC','GND_IN','GND','+12V_BUS'],Q1=['+12V_D']*3+['Q1_G']+['+12V_SW']*4).items():
 assert [N[r,str(i+1)] for i in range(len(ns))]==ns,r
print('PASS new networks, Q1 pin order and L5 intended winding connections')
paste=set(re.findall(r'%TO.C,(.*?)\*%',file('gerbers/*F_Paste*').read_text()))
check(paste==fitted-{'J1','J2','J3','SW1'} and len(paste)==159,'paste for all 159 SMT parts only, no paste on DNP, test, shield or through-hole locations')
d=file('gerbers/*-PTH.drl').read_text()
hits=lambda t:set(re.findall(r'X([\d.]+)Y(-?[\d.]+)',t))
H={(float(x),float(y)) for x,y in hits(d.split('\nT1\n')[1].split('\nT2\n')[0])}
expect={(x,y) for x in [65.8,67.2] for y in [-72.8,-74.,-75.2,-90.8,-92.,-93.2]}|{(x,y) for x in [72.41,73.59] for y in [-55.41,-56.59]}
check(H==expect and 'ViaDrill\nT1C0.200' in d and '(capping yes)' in p and '(filling yes)' in p,'all 16 via-in-pad drills are 0.20 mm ViaDrill at expected coordinates, CAD filling and capping enabled')
check(d.count('G85')==3 and 'X40.3Y-68.15G85X42.3Y-68.15' in d and 'X37.8Y-62.5G85X37.8Y-64.5' in d and 'X43.8Y-62.5G85X43.8Y-64.5' in d,'J1 three slots and corrected pin 3 center')
check(len(hits(file('gerbers/*-NPTH.drl').read_text()))==4,'four non-plated mounting holes')
check('Errors 0  Warnings 0' in Path('verification/erc.rpt').read_text() and all(t in Path('verification/drc.rpt').read_text() for t in ['0 DRC violations','0 unconnected pads','0 Footprint errors']),'KiCad reports show clean ERC, DRC, routing and schematic parity')
fs=sorted(Path('gerbers').glob('*'))
with zipfile.ZipFile(file('jlcpcb/*zip')) as z:
 check(len(z.namelist())==len(fs)==13 and z.testzip() is None and all(z.read(f.name)==f.read_bytes() for f in fs),'13 ZIP members, CRC and byte equality against generated plots, drills and job file')
for r in ['U11','C64','C65','C66','D14','R45','R46','D1','D2','J1','U3','U4','U7']:
 print(r,cpl[r]['Mid X'],cpl[r]['Mid Y'],cpl[r]['Rotation'])

import json
job=json.loads(file('gerbers/*job').read_text())
check([l['Thickness'] for l in job['MaterialStackup'] if l['Type']=='Copper']==[.035,.0152,.0152,.035] and job['GeneralSpecs']['BoardThickness']==1.6 and job['GeneralSpecs']['LayerNumber']==4,'job declares 4 layers and intended outer and inner copper')
for r,ns in dict(U11=['U11_UV','U11_OV',None,None,'+5V_FLT','+5V_OUT','U11_SLEW','GND','U11_ILM',None],R47=['+5V_FLT','U11_UV'],R48=['U11_UV','U11_OV'],R49=['U11_OV','GND'],R50=['U11_ILM','GND'],R51=['+5V_FLT','GND'],C67=['U11_SLEW','GND'],C68=['+5V_OUT','GND'],FB1=['+5V_PRE','+5V_FLT'],C52=['+12V_D','GND_IN'],C55=['U8_SS','GND']).items():
 for i,n in enumerate(ns,1):
  v=N[r,str(i)]
  assert (n==v if n else v.startswith('unconnected-')), (r,i,v)
check('F2' not in parts and set(nets['+5V_OUT'])=={('D13','1'),('R30','1'),('U11','6'),('C62','1'),('J2','6'),('D11','1'),('C68','1')} and N['U3','3']=='+12V_BUS' and N['L1','2']=='+5V_PRE','U11 5 to 6 is the only intended feed from the buck to J2.6, no PTC shunt. Divider, current limit, bypasses, ramp and input damping connected')
for r,code in {'U11':'C3662799','R47':'C4216','R48':'C23186','R49':'C25804','R50':'C17520','R51':'C17520','C55':'C1621','C67':'C1621','C64':'C2836437','J1':'C720557'}.items():
 assert field(parts[r],'property "LCSC"')==code,r
u=blocks(parts['U11'],'pad ',2)
def shape(pa):return (pa.split('"')[1],*nums(pa,'at')[:2],*nums(pa,'size'))
expected=set()
for d in (-1,1):
 for j,y in enumerate([-.7,-.225,.225,.7]):
  i=str(j+1 if d==-1 else 10-j)
  expected.add((i,d*.9,y,.6,.3 if j in [0,3] else .25))
  if j in [0,3]:expected.add((i,d*.725,math.copysign(.875,y),.25,.65))
 expected.add(('5' if d<0 else '6',d*.25,0,.3,2.4))
check(expected=={shape(pa) for pa in u if pa.split('"')[1]} and all(field(pa,'net')==N['U11',pa.split('"')[1]] for pa in u if pa.split('"')[1]),'RPW0010A land centers, dimensions and all multi-part pin nets match TI top view')
st=file('gerbers/*F_Paste*').read_text().split('%TO.C,U11*%')[1].split('%TD')[0]
flashes={(int(x),int(y)) for x,y in re.findall(r'X(\d+)Y(-?\d+)D03',st)}
check(len(flashes)==16 and all((x,y) in flashes for x in (101450000,101950000) for y in (-28070000,-29330000)),'U11 stencil contains 16 flashes including four split power apertures')

check(len(rows('simulation/startup*csv'))==72 and all(t['last5ms']=='PASS' for t in rows('simulation/startup*csv')), '72 recorded startup and dip cases meet the model final-voltage check')
check(len(rows('simulation/input*csv'))==30,'30 surge cases recorded')
check(len(list(Path('jlcpcb').iterdir()))==3,'only three files in upload directory')
check(len(rows('simulation/inrush.csv'))==108,'108 linear-ramp sensitivity cases recorded')
check(abs(pads['J1','3'][1]-pads['J1','2'][1]-3.5)<1e-6 and abs(pads['J1','2'][2]-pads['J1','3'][2]-4.65)<1e-6,'J1 pin 3 offset is +3.50, -4.65 mm relative to pin 2')
check('ENIG' in job['GeneralSpecs']['Finish'] and '5'==job['GeneralSpecs']['ProjectId']['Revision'],'Rev5 and ENIG in job metadata')
