"""Run from CMOS_RESULTS with python3 CMOS_INVERTER_01.py [--pvt]."""
from pathlib import Path
import argparse, csv, os, re, shutil, subprocess, tempfile
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

CELL = 'CMOS_INVERTER_01'
LIB = Path(os.getenv('PDK_ROOT','/usr/local/share/pdk'))/'sky130A/libs.tech/ngspice/sky130.lib.spice'
cases = {'Reference':'_reference','Geometry':'','PEX':'_PEX'}

def cross(x,y,level,up=True,start=-np.inf,stop=np.inf):
    z=(y-level)*(1 if up else -1)
    hits=np.flatnonzero((z[:-1]<0)&(z[1:]>=0)&(x[:-1]>=start)&(x[1:]<=stop))
    if len(hits)!=1:
        raise ValueError(f'Expected one crossing of {level}, found {len(hits)} in {start}..{stop}')
    i=hits[0]
    return x[i]-z[i]*(x[i+1]-x[i])/(z[i+1]-z[i])

def analyze(dc,tr,v):
    _,x,y,idd=dc.T
    time,a,b,current=tr.T
    t=time*1e9
    if not (np.all(np.isfinite(dc)) and np.all(np.isfinite(tr)) and
            np.all(np.diff(x)>0) and x[0]<.001 and x[-1]>.999*v and
            y[0]>.9*v and y[-1]<.1*v and t[-1]>=7 and np.all(np.diff(t)>0)):
        raise ValueError('Incomplete sweep or invalid logic levels. Inspect the log and data.')
    gain=-np.gradient(y,x)
    vm=cross(x,x-y,0)
    vil=cross(x,gain,1)
    vih=cross(x,gain,1,False)
    if not vil<vm<vih: raise ValueError('Check VTC thresholds')
    voh,vol=np.interp([vil,vih],x,y)
    def edge(signal,fraction,rising,start):
        return cross(t,signal,v*fraction,rising,start,start+1.5)
    fall=lambda q:edge(b,q,False,4.9)
    rise=lambda q:edge(b,q,True,6.9)
    phl=(fall(.5)-edge(a,.5,True,4.9))*1000
    plh=(rise(.5)-edge(a,.5,False,6.9))*1000
    power=-v*current*1e6
    grid=np.r_[4.,t[(t>4)&(t<8)],8.]
    if t[-1]<8: raise ValueError('Transient ended early')
    p=np.interp(grid,t,power)
    energy=np.sum(np.diff(grid)*(p[1:]+p[:-1])/2)
    avg=energy/4
    delay=(phl+plh)/2
    static=-v*idd[[0,-1]]*1e6
    metrics={'VM_V':vm,'VIL_V':vil,'VIH_V':vih,'VOH_V':voh,'VOL_V':vol,
        'NML_V':vil-vol,'NMH_V':voh-vih,'peak_abs_gain':max(gain),
        'rise_ps':(rise(.9)-rise(.1))*1000,'fall_ps':(fall(.1)-fall(.9))*1000,
        'tPHL_ps':phl,'tPLH_ps':plh,'delay_ps':delay,
        'static_input0_nW':static[0]*1000,'static_input1_nW':static[1]*1000,
        'average_uW':avg,'switching_est_uW':avg-static.mean(),
        'cycle_fJ':energy,'PDP_aJ':avg*delay}
    return metrics,[(x,y),(x,gain),(t,b),((t-5)*1000,b),((t-7)*1000,b),(t,power)]

def simulate(folder,case,corner,v,temp):
    tag=f'{corner}_{v}_{temp}_{case}'
    deck=folder/(tag+'.cir')
    deck.write_text(f"""* Inverter characterization {tag}
.lib "{LIB}" {corner}
.include {CELL}{cases[case]}.spice
.temp {temp}
.options reltol=1e-5 abstol=1e-15 vntol=1e-8
VDD supply 0 {v}
VIN in 0 DC 0 PULSE(0 {v} 1n 20p 20p 1.98n 4n)
Xinv in out supply 0 {CELL}
Cload out 0 10f
.control
set wr_singlescale
set numdgt=15
dc VIN 0 {v} 0.001
wrdata {tag}_dc.dat v(in) v(out) i(VDD)
tran 1p 9n 0 1p
wrdata {tag}_tr.dat v(in) v(out) i(VDD)
quit
.endc
.end
""")
    run=subprocess.run(['ngspice','-b',deck.name],cwd=folder,stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT,text=True)
    log=deck.with_suffix('.log')
    log.write_text(run.stdout)
    files=[folder/(tag+s+'.dat') for s in ('_dc','_tr')]
    if run.returncode or re.search(r'(?im)^\s*(?:error|fatal)|singular matrix|simulation interrupted|timestep too small',run.stdout) or not all(f.exists() for f in files):
        raise SystemExit(f'Simulation failed. Check {log}\n'+run.stdout[-900:])
    return analyze(*map(np.loadtxt,files),v)

def plot(folder,data):
    for i,(name,xlabel,ylabel) in enumerate([
        ('Voltage transfer','Input (V)','Output (V)'),('Gain','Input (V)','−dVout/dVin'),
        ('Switching','Time (ns)','Output (V)'),('Falling edge','Time from input rise (ps)','Output (V)'),
        ('Rising edge','Time from input fall (ps)','Output (V)'),('Supply power','Time (ns)','Power (µW)')]):
        fig,ax=plt.subplots(figsize=(9,5),constrained_layout=True)
        for (label,series),style,color in zip(data.items(),['-','--',':'],['#104a86','#008572','#d24c17']):
            ax.plot(*series[i],style,color=color,lw=2.4,label=label)
        if i in (3,4): ax.set_xlim(-30,400)
        if i in (2,5): ax.set_xlim(4,8)
        if i==0: ax.plot([0,1.8],[0,1.8],color='gray',lw=1)
        ax.set(xlabel=xlabel,ylabel=ylabel,title=f'SKY130 inverter  |  {name}  ·  TT, 1.8 V, 27 °C')
        ax.grid(alpha=.2)
        ax.legend()
        fig.savefig(folder/(name.replace(' ','_')+'.png'),dpi=180)
        plt.close(fig)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pvt',action='store_true',help='Add two illustrative stress points')
    args=parser.parse_args()
    if not shutil.which('ngspice'): raise SystemExit('ngspice missing from PATH')
    if not LIB.is_file(): raise SystemExit(f'Model library missing at {LIB}. Check PDK_ROOT.')
    folder=Path(tempfile.mkdtemp(prefix='inverter_',dir='.')).resolve()
    print('Results folder',folder,flush=True)
    for case,suffix in cases.items():
        src=Path(CELL+suffix+'.spice')
        s=src.read_text()
        if not re.search(r'(?im)^\s*\.subckt\s+CMOS_INVERTER_01\s+VIN\s+VOUT\s+VDD\s+GND\s*$',s):
            raise SystemExit(f'Check port order in {src}')
        if case=='PEX':
            caps=re.findall(r'(?im)^\s*c\S+\s+(\S+)\s+(\S+)\s+\S+',s)
            if len(caps)!=6 or any(n.upper() not in ['VIN','VOUT','VDD','GND'] for pair in caps for n in pair):
                raise SystemExit('PEX differs from the six-capacitor layout. Inspect it before running.')
        shutil.copy2(src,folder)
    shutil.copy2(__file__,folder)
    points=[('tt',1.8,27)]
    if args.pvt: points.extend([('ss',1.62,100),('ff',1.95,-40)])
    report=['# SKY130 inverter characterization','','10 fF load, 250 MHz input, 20 ps linear edges. Each data file contains sweep or time, VIN, VOUT and signed supply-source current in SI units.',
        'Reference uses design W/L. Geometry includes extracted junction areas and perimeters. PEX adds six explicit capacitors. No distributed resistance extraction.',
        'VM is the unity-line crossing. VIL and VIH use slope −1. VOH and VOL are evaluated at VIL and VIH. Timing uses 10–90% edges and 50% delays.',
        'Supply energy is integrated from 4 to 8 ns. Switching power subtracts mean endpoint leakage and includes short-circuit power. PDP uses total average power and mean delay.','']
    with (folder/'metrics.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['corner','VDD_V','temp_C','metric',*cases,'PEX_minus_reference','PEX_minus_geometry'])
        for point in points:
            results={}
            curves={}
            for case in cases:
                print('Running',*point,case,flush=True)
                results[case],curves[case]=simulate(folder,case,*point)
            if point==points[0]: plot(folder,curves)
            report.extend([f'## {point[0].upper()} · {point[1]} V · {point[2]} °C','',
                '| Metric | Reference | Geometry | PEX |','|---|---:|---:|---:|'])
            print('Metric                    Reference     Geometry          PEX')
            for key in results['Reference']:
                a,b,c=[r[key] for r in results.values()]
                writer.writerow([*point,key,a,b,c,c-a,c-b])
                print(f'{key:22} {a:12.6g} {b:12.6g} {c:12.6g}')
                report.append(f'| {key} | {a:.6g} | {b:.6g} | {c:.6g} |')
            report.append('')
            f.flush()
            (folder/'README.md').write_text('\n'.join(report))
    print('Finished',folder)

if __name__=='__main__': main()
