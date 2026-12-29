"""Run with python3 PMOS_01_grounded.py inside WSL. Uses only a copy of the layout."""
from pathlib import Path
import re, os, shutil, subprocess, tempfile, csv, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path('/mnt/e/VLSI/Magic_VLSI/02_PMOS_Transistor')
src=root/'PMOS_01.mag'
pdk=Path(os.environ.get('PDK_ROOT','/usr/local/share/pdk'))/'sky130A/libs.tech'
rc=pdk/'magic/sky130A.magicrc'
setup=pdk/'netgen/sky130A_setup.tcl'
lib=pdk/'ngspice/sky130.lib.spice'
def require(ok,msg):
    if not ok: raise SystemExit('STOP — '+msg)
def run(cmd,log,stdin=None):
    p=subprocess.run(list(map(str,cmd)),input=stdin,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,errors='replace')
    Path(log).write_text(p.stdout)
    print(p.stdout[-950:])
    require(p.returncode==0,'See '+log)
    return p.stdout
def read(name): return Path(name).read_text()
def main():
    global folder
    for f in (src,rc,setup,lib):
        require(f.is_file() and f.stat().st_size>0,'Missing or empty '+str(f))
    for tool in ('magic','netgen-lvs','ngspice'):
        require(shutil.which(tool),'Missing '+tool)
    folder=Path(tempfile.mkdtemp(prefix='grounded_',dir=root))
    print('Output folder',folder,flush=True)
    shutil.copyfile(src,folder/src.name)
    if Path(__file__).is_file(): shutil.copyfile(__file__,folder/'PMOS_01_grounded.py')
    os.chdir(folder)
    Path('PMOS_01_reference.spice').write_text("""* Intended SKY130 PMOS
.subckt PMOS_01 D G S B
X1 D G S B sky130_fd_pr__pfet_01v8 W=1 L=0.15
.ends PMOS_01
""")
    tcl="""load PMOS_01
select top cell
box values -0.5um -0.5um 3um 3.5um
drc check
drc catchup
drc count
drc why
puts "ERROR_GROUPS=[llength [drc listall why]]"
extract all
ext2spice lvs
ext2spice -o PMOS_01.spice
ext2spice cthresh 0
ext2spice -o PMOS_01_PEX.spice
gds write PMOS_01.gds
quit -noprompt
"""
    Path('extract.tcl').write_text(tcl)
    out=run(['magic','-dnull','-noconsole','-rcfile',rc],'magic.log',tcl)
    require('ERROR_GROUPS=0' in out and 'No errors found' in out and not re.search(r'has [1-9]\d* error tiles|invalid command|couldn.t be read',out,re.I),'Check magic.log for DRC or Tcl errors')
    for f in ['PMOS_01.ext','PMOS_01.gds','PMOS_01.spice','PMOS_01_PEX.spice']:
        require(Path(f).is_file() and Path(f).stat().st_size>0,'Missing or empty '+f)
    require(Path('PMOS_01.gds').read_bytes()[:4]==bytes([0,6,0,2]),'Invalid GDS header')
    for f in ['PMOS_01.spice','PMOS_01_PEX.spice']:
        lines=[x.lower().split() for x in read(f).splitlines() if x.strip()]
        require(['.subckt','pmos_01','d','g','s','b'] in lines,'Check port order in '+f)
        dev=[x for x in lines if x[0].startswith('x')]
        require(len(dev)==1 and dev[0][1:6]==['d','g','s','b','sky130_fd_pr__pfet_01v8'],'Check PFET and pin mapping in '+f)
    caps=[x for x in lines if x[0].startswith('c')]
    require(caps,'No extracted capacitors in PEX file')
    run(['netgen-lvs','-batch','lvs','PMOS_01.spice PMOS_01','PMOS_01_reference.spice PMOS_01',setup,'PMOS_01_LVS.log'],'netgen.log')
    report=read('PMOS_01_LVS.log')
    require('Circuits match uniquely' in report and 'Cell pin lists are equivalent' in report and not re.search('property errors|mismatch|do not match|failed',report,re.I),'Inspect PMOS_01_LVS.log')
    print('DRC and LVS passed. GDS header checked. Capacitors:',len(caps))
    expose_substrate()
    simulate()
    analyze()
    shutil.make_archive(str(folder),'zip',folder)
    print('Finished. Results:',folder,'\nArchive:',str(folder)+'.zip')
    print('Open in KLayout with: klayout "'+str(folder/'PMOS_01.gds')+'"')
def expose_substrate():
    # Keep the four-pin LVS view intact. Only the simulation view gets a fifth port.
    require(re.search(r'(?im)^substrate\s+"VSUBS"',read('PMOS_01.ext')),'Unexpected substrate in .ext')
    lines=read('PMOS_01_PEX.spice').splitlines()
    hits=0
    headers=0
    for n,line in enumerate(lines):
        parts=line.lower().split()
        if parts==['.subckt','pmos_01','d','g','s','b']:
            lines[n]=line.rstrip()+' VSUBS'
            headers+=1
        elif 'vsubs' in parts and not line.lstrip().startswith('*'):
            require(parts[0].startswith('c') and 'vsubs' in parts[1:3],'Inspect substrate element '+line)
            hits+=1
    require(headers==1 and hits>0,'Review PMOS_01_PEX.spice for VSUBS and ports')
    Path('PMOS_01_PEX_sim.spice').write_text('\n'.join(lines)+'\n')
    print('Simulation substrate grounded. VSUBS capacitors:',hits)
def simulate():
    common=f"""* PMOS comparison at 27 C
.lib "{lib}" tt
.include PMOS_01_PEX_sim.spice
.temp 27
VDD supply 0 1.8
Xpre dp g supply supply sky130_fd_pr__pfet_01v8 w=1 l=0.15 ad=0.525 as=0.525 pd=3.05 ps=3.05
Xpost dq g supply supply 0 PMOS_01
"""
    load="""Rp dp 0 5k
Rq dq 0 5k
Cp dp 0 1f
Cq dq 0 1f
"""
    cases={
    'DC':('VG supply g 0\nVP dp 0 0\nVQ dq 0 0\n','dc VG 0 1.8 1m','i(VP) i(VQ)'),
    'AC':(load+'VIN g 0 DC 0.9 AC 1\n','ac dec 120 10 1e12\nlet ap = db(v(dp))\nlet aq = db(v(dq))\nlet pp = 57.295779513*ph(v(dp))\nlet pq = 57.295779513*ph(v(dq))','ap aq pp pq'),
    'TRAN':(load+'VIN g 0 PULSE(0 1.8 1n 10p 10p 2n 4n)\n','tran 0.25p 5n 0 0.25p','v(g) v(dp) v(dq)')}
    for key,(circuit,analysis,vectors) in cases.items():
        stem='PMOS_01_COMPARE_'+key
        deck=common+circuit+f""".control
set numdgt=15
set wr_vecnames
set wr_singlescale
{analysis}
wrdata {stem}.dat {vectors}
write {stem}.raw
quit
.endc
.end
"""
        Path(stem+'.spice').write_text(deck)
        out=run(['ngspice','-b',stem+'.spice'],stem+'.log')
        require(not re.search(r'singular matrix|stepping failed|error:|simulation aborted|timestep too small|fatal error',out,re.I) and all(Path(stem+e).is_file() and Path(stem+e).stat().st_size for e in ['.raw','.dat']),'Inspect '+stem+'.log')
def analyze():
    def data(key):
        a=np.loadtxt('PMOS_01_COMPARE_'+key+'.dat',skiprows=1).T
        require(np.isfinite(a).all() and np.all(np.diff(a[0])>=0),'Check '+key+' data')
        return a
    x,i,j=data('DC')
    f,a,b,p,q=data('AC')
    t,g,u,v=data('TRAN')
    require(len(x)==1801 and f[-1]>9e11 and t[-1]>=4.9e-9,'Incomplete sweep')
    def cross(x,y,z,up=True):
        d=(y-z)*(1 if up else -1)
        k=np.where((d[:-1]<0)&(d[1:]>=0))[0]
        if not len(k): return np.nan
        n=k[0]
        return x[n]-d[n]*(x[n+1]-x[n])/(d[n+1]-d[n])
    def metrics(i,a,u):
        lo=np.median(u[(t>1.8e-9)&(t<2.8e-9)])
        hi=np.median(u[t<0.9e-9])
        require(hi>lo and i[-1]>0,'Review PMOS current direction or output swing')
        def edge(up,frac):
            sel=(t>2.9e-9) if up else (t<2.9e-9)
            return cross(t[sel],u[sel],lo+frac*(hi-lo),up)
        phl=edge(False,.5)-cross(t,g,.9)
        plh=edge(True,.5)-cross(t,g,.9,False)
        return [i[-1]*1e6,i[0]*1e12,i[-1]/i[0] if i[0]>0 else np.nan,cross(x,i,1e-6/0.15),np.gradient(i,x).max()*1e6,a[0],10**cross(np.log10(f),a,a[0]-3,False)/1e9,hi,lo,(edge(True,.9)-edge(True,.1))*1e12,(edge(False,.1)-edge(False,.9))*1e12,phl*1e12,plh*1e12,(phl+plh)*5e11]
    names=['Ion (uA)','Ioff (pA)','Ion/Ioff','|Vth| at 6.667 uA (V)','Peak gm (uS)','Gain at 10 Hz (dB)','Bandwidth (GHz)','High (V)','Low (V)','Rise (ps)','Fall (ps)','tPHL (ps)','tPLH (ps)','Mean delay (ps)']
    rows=list(zip(names,metrics(i,a,u),metrics(j,b,v)))
    with open('PMOS_01_METRICS.csv','w',newline='') as h:
        w=csv.writer(h)
        w.writerow(['Metric','Pre','Post','Change % (linear quantities)'])
        for n,r,s in rows:
            w.writerow([n,r,s,100*(s-r)/r if r and 'dB' not in n else ''])
            print(f'{n:26} {r:12.6g} {s:12.6g}')
    Path('graphs').mkdir(exist_ok=True)
    def plot(name,x,y,z,xl,yl,scale='linear',ys='linear'):
        fig,ax=plt.subplots(figsize=(9,5),layout='constrained')
        ax.plot(x,y,label='Pre-layout',color='#154d85',lw=2.6)
        ax.plot(x,z,'--',label='Post-layout',color='#d65319',lw=1.8)
        ax.set(xlabel=xl,ylabel=yl,xscale=scale,yscale=ys,title='SKY130 PMOS  |  '+name[3:].replace('_',' '))
        ax.grid(alpha=.22); ax.legend()
        fig.savefig('graphs/'+name+'.png',dpi=180); plt.close(fig)
    plot('01_Drain_current',x,i*1e6,j*1e6,'VSG (V)','Current magnitude (µA)')
    plot('02_Log_current',x,abs(i),abs(j),'VSG (V)','Current magnitude (A)',ys='log')
    plot('03_Transconductance',x,np.gradient(i,x)*1e6,np.gradient(j,x)*1e6,'VSG (V)','gm (µS)')
    plot('04_Gain',f,a,b,'Frequency (Hz)','Gain (dB)','log')
    plot('05_Phase',f,p,q,'Frequency (Hz)','Phase (degrees)','log')
    plot('06_Output',t*1e9,u,v,'Time (ns)','Voltage (V)')
    for nm,start in [('07_Falling_edge',1),('08_Rising_edge',3.01)]:
        xx=(t*1e9-start)*1000
        sel=(xx>-10)&(xx<100)
        plot(nm,xx[sel],u[sel],v[sel],'Time from input edge start (ps)','Output (V)')
    Path('README.md').write_text("""# SKY130A PMOS layout and characterization

Magic DRC and Netgen LVS passed against the single-device reference. See the logs for details.
GDS export received a header check. Independent GDS inspection remains separate.
The simulation-only PEX view exposes VSUBS as a fifth pin tied to ideal ground. B and S connect to 1.8 V.
The PEX deck includes extracted capacitances. It does not model distributed wire resistance.

TT, 27 °C, 1.8 V. The 1 µm × 0.15 µm reference uses matched diffusion areas and perimeters.
DC sweeps VSG at VSD = 1.8 V. Threshold magnitude uses 1 µA × W/L.
AC and transient use a 5 kΩ pull-down and 1 fF load. AC gate bias is 0.9 V.
Bandwidth is the first 3 dB drop from the gain at 10 Hz. Edge times use 10–90% of measured swing.
Delays use 0.9 V at the input and the measured output midpoint. These are test circuit results.
A NaN indicates an unavailable measurement. See PMOS_01_METRICS.csv and graphs/.
""")
    require(np.isfinite([r[1:] for r in rows]).all(),'Missing measurement. Review CSV and plots.')
if __name__=='__main__': main()
