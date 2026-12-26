#!/usr/bin/env python3
"""Builds the crowd sounds in ../crowd from scratch: hundreds of separate voices and claps, placed around a stadium.
No recordings are used. Needs numpy, scipy and ffmpeg. To use a real recording instead, save it over one of the mp3 files."""
import numpy as np, os, subprocess, wave
from scipy.signal import lfilter, fftconvolve, butter
SR=32000; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','crowd'); os.makedirs(OUT,exist_ok=True)
VOW={'a':[(800,90),(1250,110),(2650,170)],'e':[(560,80),(1850,120),(2550,170)],'o':[(480,70),(860,90),(2500,170)],'u':[(340,60),(780,80),(2300,160)]}
def reson(x,f,bw):
    r=np.exp(-np.pi*bw/SR); return lfilter([(1-r)],[1,-2*r*np.cos(2*np.pi*f/SR),r*r],x)
def vowel(x,v,sz):
    return sum(reson(x,f*sz,b*1.5)*g*(f/500) for (f,b),g in zip(VOW[v],(1,.75,.4)))
def glot(f0,rng):
    """voice source: a soft pulse train with a little roughness"""
    n=len(f0); jit=np.interp(np.arange(n),np.arange(0,n+400,400),1+rng.normal(0,.012,n//400+2)[:len(np.arange(0,n+400,400))])
    p=np.cumsum(f0*jit)/SR+rng.random(); q=p%1; s=np.where(q<.6,np.sin(np.pi*q/.6)**2,0); s=np.diff(s,prepend=0); return s*12+rng.normal(0,.035,n)
def shout(rng,dur,kind):
    n=int(dur*SR); t=np.linspace(0,1,n); woman=rng.random()<.42; base=rng.uniform(250,390) if woman else rng.uniform(150,270); sz=rng.uniform(1.08,1.2) if woman else rng.uniform(.92,1.05)
    if kind=='yeah': f0=base*(1+.35*np.sin(np.pi*np.minimum(1,t*1.25))**.8-.18*t); v=('e','a')
    elif kind=='woo': f0=base*1.25*(1+.55*np.sin(np.pi*t**.7)); v=('u','u')
    elif kind=='ooh': f0=base*(.9+.4*t); v=('u','o')
    else: f0=base*(1.1-.12*t+.05*np.sin(2*np.pi*t*dur*rng.uniform(4,6))); v=('o','a')
    g=glot(f0,rng); mix=np.clip((t-.08)/.25,0,1); x=vowel(g,v[0],sz)*(1-mix)+vowel(g,v[1],sz)*mix
    env=np.minimum(1,t*dur/rng.uniform(.05,.16))*np.minimum(1,(1-t)*dur/rng.uniform(.25,.6)); x=x*env
    return x/(np.sqrt((x*x).mean())+1e-9)
def clap(rng):
    n=int(.05*SR); t=np.arange(n)/SR; x=rng.normal(0,1,n)*np.exp(-t/rng.uniform(.003,.009)); x[:int(.0015*SR)]*=1.5
    f=rng.uniform(750,2300); y=reson(x,f,f*.45)*3+x*.12; return y/np.abs(y).max()
def place(buf,x,at,g,wrap=False):
    i=int(at*SR)
    if wrap: np.add.at(buf,(i+np.arange(len(x)))%len(buf),x*g)
    elif i<len(buf): m=min(len(x),len(buf)-i); buf[i:i+m]+=x[:m]*g
def room(x,rng,wet=.6,t60=1.5,circular=False):
    n=int(t60*SR); t=np.arange(n)/SR; ir=rng.normal(0,1,n)*np.exp(-6.9*t/t60)*np.minimum(1,t/.02); b,a=butter(1,2600/(SR/2)); ir=lfilter(b,a,ir); ir/=np.sqrt((ir**2).sum())
    if circular: y=np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(ir,len(x)),len(x))
    else: y=fftconvolve(x,ir)[:len(x)]
    return x*(1-wet)+y*wet
def shape(x,lo,hi):
    b,a=butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return lfilter(b,a,x)
def save(name,x,rms,fade=True):
    x=x*rms/np.sqrt((x**2).mean()); x=np.tanh(x*1.1)/1.1
    if fade: k=int(.5*SR); x[-k:]*=np.linspace(1,0,k)**1.5; x[:200]*=np.linspace(0,1,200)
    p='/tmp/_c.wav'; w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes()); w.close()
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',p,'-b:a','64k','-map_metadata','-1',f'{OUT}/{name}.mp3'],check=True); print(name,round(len(x)/SR,1),'s peak',round(float(np.abs(x).max()),2))
def curve(n,pts):
    return np.interp(np.arange(n)/SR,[p[0] for p in pts],[p[1] for p in pts])
# gentle murmur: people chatting, made to loop without a join. Each talker keeps one voice and speaks in phrases with a tune, gaps and consonants.
# The far ones blur together. The near ones stay clear, because too much echo or too many voices at once turns into a hiss like wind
def speech(rng,base,sz,laugh=False):
    """one phrase, or a laugh, in a voice of pitch base and size sz"""
    k=rng.integers(4,8) if laugh else rng.integers(3,11); L=rng.uniform(.15,.2,k) if laugh else rng.uniform(.12,.27,k); L[-1]*=1.4
    ends=np.cumsum(L); n=int(ends[-1]*SR); t=np.arange(n)/SR; mid=ends-L/2
    tune=base*(np.linspace(1.5,1.05,k) if laugh else np.linspace(1.15,.88,k)*(1+rng.normal(0,.1,k))); src=glot(np.interp(t,mid,tune),rng)
    vs=['a']*k if laugh else rng.choice(list(VOW),k); x=np.zeros(n)
    for v in set(vs): x+=vowel(src,v,sz)*np.interp(t,mid,[float(u==v) for u in vs])
    x/=np.sqrt((x*x).mean())+1e-9; env=np.zeros(n); hiss=np.zeros(n)
    for i in range(k):
        s,e=int((ends[i]-L[i])*SR),int(ends[i]*SR); u=np.linspace(0,1,e-s); env[s:e]=rng.uniform(.55,1)*np.minimum(1,u/.18)*np.minimum(1,(1-u)/.4)**.8
        if laugh or rng.random()<.55:
            m=min(int(rng.uniform(.02,.08)*SR),e-s); f=rng.uniform(900,1500) if laugh else rng.uniform(2200,4800); hiss[s:s+m]+=reson(rng.normal(0,1,m),f,f*.5)*np.hanning(m)*(2.5 if laugh else 4)
    return x*env+hiss
def talkers(rng,sec,people,rest,lo=.3):
    """people talking on and off all the way round the loop"""
    b=np.zeros(sec*SR)
    for _ in range(people):
        woman=rng.random()<.45; base=rng.uniform(175,250) if woman else rng.uniform(95,155); sz=rng.uniform(1.1,1.2) if woman else rng.uniform(.93,1.05); g=rng.uniform(lo,1)**1.5; at=rng.uniform(0,sec); end=at+sec
        while at<end-1.5: x=speech(rng,base*rng.uniform(.95,1.15),sz,rng.random()<.07); place(b,x,at%sec,g*rng.uniform(.7,1.1),True); at+=len(x)/SR+rng.uniform(*rest)
    return b
def murmur(name,seed,sec=24):
    rng=np.random.default_rng(seed); u=lambda v:v/np.sqrt((v*v).mean())
    far=room(talkers(rng,sec,60,(.3,1.8)),rng,.6,1.1,True); mid=room(talkers(rng,sec,16,(.4,2.5)),rng,.3,.8,True); near=room(talkers(rng,sec,5,(1.5,5),.6),rng,.18,.6,True)
    calls=np.zeros(sec*SR)
    for i in range(7): place(calls,shout(rng,rng.uniform(.4,.9),rng.choice(['oh','yeah'])),(i+rng.uniform(.1,.9))*sec/7,rng.uniform(.4,1),True)
    for _ in range(3):
        at=rng.uniform(0,sec); per=rng.uniform(.24,.32); k=clap(rng)
        for j in range(rng.integers(4,8)): place(calls,k,(at+j*per*rng.normal(1,.02))%sec,rng.uniform(1.5,2.5),True)
    b=u(far)+.8*u(mid)+.42*u(near)+.17*u(room(calls,rng,.5,1.2,True)); loop(name,b,200,3400,.122)
def crowdvoices(b,rng,count,kinds,first,spread,dur,g0=1):
    for _ in range(count):
        place(b,shout(rng,rng.uniform(*dur),rng.choice(kinds)),first+abs(rng.normal(0,spread)),g0*rng.uniform(.25,1)**1.6)
def claps(b,rng,people,start,stop,g0):
    bank=[clap(rng) for _ in range(90)]
    for _ in range(people):
        g=g0*rng.uniform(.2,1)**1.8; at=start+abs(rng.normal(0,.35)); end=stop-abs(rng.normal(0,.9)); per=rng.uniform(.19,.29); k=bank[rng.integers(90)]
        while at<end: place(b,k,at,g*rng.uniform(.7,1.1)); at+=per*rng.normal(1,.07)
def roar(n,rng,pts):
    x=shape(rng.normal(0,1,n),350,2300); w=np.interp(np.arange(n),np.arange(0,n+3200,3200),rng.uniform(.75,1.2,n//3200+2)[:len(np.arange(0,n+3200,3200))]); return x*w*curve(n,pts)
def lift(name,seed):
    rng=np.random.default_rng(seed); n=int(3.0*SR); b=np.zeros(n); crowdvoices(b,rng,70,['ooh','ooh','oh'],.12,.3,(1.0,1.9)); b=room(b,rng,.65)*curve(n,[(0,.2),(.9,1),(1.5,.85),(3,0)]); save(name,shape(b,180,3200),.12)
def applause(name,seed):
    rng=np.random.default_rng(seed); n=int(5.6*SR); b=np.zeros(n); claps(b,rng,230,.02,5.0,1.0); v=np.zeros(n); crowdvoices(v,rng,45,['yeah','woo','yeah','oh'],.05,.5,(.6,1.4)); crowdvoices(v,rng,14,['woo','yeah'],1.6,1.1,(.5,1.0),.8)
    b=b/np.sqrt((b*b).mean())+.55*v/np.sqrt((v*v).mean()); b=room(b,rng,.38,1.1)*curve(n,[(0,.7),(.35,1),(2.8,.9),(5.6,.15)]); save(name,shape(b,220,7000),.17)
def cheer(name,seed):
    rng=np.random.default_rng(seed); n=int(6.0*SR); v=np.zeros(n); crowdvoices(v,rng,190,['yeah','yeah','woo','oh'],.02,.28,(1.2,2.8)); crowdvoices(v,rng,110,['yeah','woo','woo'],1.3,1.3,(.7,1.7),.8)
    c=np.zeros(n); claps(c,rng,130,.7,5.6,1); r=roar(n,rng,[(0,.3),(.35,1),(2.4,.75),(6,.05)]); u=lambda x:x/np.sqrt((x*x).mean())
    b=u(v)+.42*u(c)+.42*u(r)
    for _ in range(rng.integers(2,5)):
        m=int(rng.uniform(.35,.8)*SR); t=np.linspace(0,1,m); f=rng.uniform(1700,2500)*(1+.25*np.sin(np.pi*t)*rng.choice([-1,1])); place(b,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t)**.4,rng.uniform(.6,3.6),rng.uniform(.1,.25))
    b=room(b,rng,.5,1.6)*curve(n,[(0,.55),(.3,1),(2.6,.85),(6,.08)]); save(name,shape(b,200,6500),.22)
# steady applause and steady cheering, made to loop. The game fades these up and down as the play unfolds
def clapbed(name,seed,sec=10):
    rng=np.random.default_rng(seed); n=sec*SR; b=np.zeros(n); bank=[clap(rng) for _ in range(90)]
    for _ in range(230):
        g=rng.uniform(.2,1)**1.8; per=sec/round(sec/rng.uniform(.19,.29)); k=bank[rng.integers(90)]; at=rng.uniform(0,per)
        while at<sec: place(b,k,(at+per*rng.normal(0,.07))%sec,g*rng.uniform(.7,1.1),True); at+=per
    loop(name,room(b,rng,.42,1.1,True),220,6500,.16)
def roarbed(name,seed,sec=10):
    rng=np.random.default_rng(seed); n=sec*SR; b=np.zeros(n)
    for _ in range(520): place(b,shout(rng,rng.uniform(.9,2.4),rng.choice(['yeah','oh','woo','oh'])),rng.uniform(0,sec),rng.uniform(.25,1)**1.6,True)
    x=np.fft.irfft(np.fft.rfft(rng.normal(0,1,n))*band(n,350,2300),n); u=lambda v:v/np.sqrt((v*v).mean())
    loop(name,room(u(b)+.4*u(x),rng,.6,1.6,True),200,5000,.18)
def band(n,lo,hi):
    f=np.fft.rfftfreq(n,1/SR); return (f/lo)**2/(1+(f/lo)**2)/(1+(f/hi)**4)
def loop(name,b,lo,hi,rms):
    n=len(b); b=np.fft.irfft(np.fft.rfft(b)*band(n,lo,hi),n); pad=int(.25*SR); save(name,np.concatenate([b[-pad:],b,b[:pad]]),rms,False)
if __name__=='__main__':
    import sys
    for i in range(2): clapbed(f'claps-{i+1}',80+i); roarbed(f'roar-{i+1}',90+i)
    if 'loops' not in sys.argv:
        murmur('murmur-1',11); murmur('murmur-2',12)
        for i in range(4): lift(f'lift-{i+1}',20+i)
        for i in range(4): applause(f'four-{i+1}',40+i)
        for i in range(5): cheer(f'cheer-{i+1}',60+i)
