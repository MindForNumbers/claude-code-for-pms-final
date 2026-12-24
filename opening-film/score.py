"""A restrained orchestral-style cue, 46 s, 120 bpm grid: felt piano, string bed, pulse, low drums, horn theme at the end."""
import numpy as np, wave
SR=48000; LEN=46; n=(LEN+4)*SR; rng=np.random.default_rng(5); f=lambda m:440*2**((m-69)/12)
dry=np.zeros((n,2));wet=np.zeros((n,2))
def add(s,at,g=1,pan=.5,send=.3):
    i=int(at*SR); j=min(n,i+len(s)); s=s[:j-i]*g; lr=np.array([np.cos(pan*np.pi/2),np.sin(pan*np.pi/2)])*1.41
    dry[i:j]+=s[:,None]*lr; wet[i:j]+=s[:,None]*lr*send
T=lambda d:np.arange(int(d*SR))/SR
def env(d,a,r): t=T(d); return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def lp(x,fc):                               # gentle low-pass in the frequency domain
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/fc)**4)**.5,len(x))
def piano(m,at,g=.2,d=3.6):
    t=T(d); s=sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.75*k))*[1,.42,.2,.09,.04][k-1] for k in range(1,6))
    s*=np.clip(t/.006,0,1); s+=lp(rng.normal(0,1,len(t)),700)*np.exp(-t*60)*.25; add(s,at,g,.5+(m-66)/90,.55)
def strings(ms,at,d,g,fc=1500,a=1.0,r=1.2,swell=None):
    t=T(d+r); e=np.clip(t/a,0,1)**1.4*np.clip((d+r-t)/r,0,1)
    if swell: e*=np.linspace(swell[0],swell[1],len(t))
    for i,m in enumerate(ms):
        for v,(dt,p) in enumerate([(-.0035,.2),(.001,.5),(.004,.8)]):
            vib=1+.0022*np.sin(2*np.pi*(4.9+.3*v)*t+v); ph=2*np.pi*np.cumsum(f(m)*(1+dt)*vib)/SR
            s=sum(np.sin(k*ph+v)/k**1.25 for k in range(1,11)); add(lp(s,fc)*e,at,g/len(ms)/2,p*.7+.15*(i%3)/2,.6)
def pulse(m,at,g): t=T(.24); s=sum(np.sin(2*np.pi*f(m)*k*t)/k**1.3 for k in range(1,8)); add(s*np.exp(-t*15)*np.clip(t/.004,0,1),at,g,.4+.2*rng.random(),.3)
def drum(at,g,lo=44): t=T(1.5); s=np.sin(2*np.pi*np.cumsum(lo+46*np.exp(-t*26))/SR)*np.exp(-t*4.2); s+=lp(rng.normal(0,1,len(t)),500)*np.exp(-t*24)*1.1; add(s,at,g,.5,.5)
def horn(m,at,d,g):
    t=T(d+.35); e=np.clip(t/.13,0,1)*np.clip((d+.35-t)/.35,0,1); ph=2*np.pi*np.cumsum(f(m)*(1+.002*np.sin(2*np.pi*5*t)*np.clip(t-.3,0,1)))/SR
    s=sum(np.sin(k*ph)*np.exp(-(k-1)/2.6) for k in range(1,12)); add(lp(s,1700)*e,at,g,.42,.6)
def air(end,d,g): t=T(d); s=rng.normal(0,1,len(t)); s=s-lp(s,2500); add(s*(t/d)**3,end-d,g,.5,.6)
def tick(at,g): t=T(.09); add((np.sin(2*np.pi*1900*t)+.5*np.sin(2*np.pi*3100*t))*np.exp(-t*85),at,g,.6,.35)
def buzz(at,g): t=T(.42); add(lp(np.tanh(2.2*np.sin(2*np.pi*155*t)*(1+.4*np.sin(2*np.pi*25*t))),900)*env(.42,.03,.05),at,g,.55,.35)
Dm,Bb,Fm,C,Gm=[50,57,62,65],[46,53,58,62],[41,53,57,60],[48,52,55,60],[43,50,58,62]
# 0-6 night: string bed, piano motif, the phone
strings([38,50,57,62],0,6,.34,900,2.2)
for at,m in [(1,74),(1.5,69),(2,65),(2.5,69),(4,76),(4.5,69),(5,65)]: piano(m,at,.2)
for at in (3,4,5): buzz(at,.1)
# 6-14 the race
for i,ch in enumerate([Dm,Bb]): strings(ch,7+i*2,2,.36,1300,.5,.8,(.7,1.1))
for k in range(16): pulse([38,45,38,50][k%4],7+k*.25,.10+.007*k)
for k in range(5): tick(7+k*.8,.05)
for k in range(8): drum(7+k*.5,.12+.035*k)
for at in (7,8,9,10): buzz(at,.06)
air(11,2.2,.12); drum(11.02,.75,36)                  # the phone goes dark
strings([38,50,53,57],11.3,2.4,.24,800,.9)
for at,m in [(12,69),(12.5,65),(13,62)]: piano(m,at,.2)
# 14-26 the evidence: steady, building
for i,ch in enumerate([Dm,Bb,Fm,C,Dm,Bb]):
    at=14+i*2; strings(ch,at,2,.36+.03*i,1300+150*i,.35,.7)
    for k in range(8): pulse(ch[0]-(12 if ch[0]>45 else 0)+[0,12,7,12][k%4],at+k*.25,.11+.008*i)
    drum(at,.36+.03*i); drum(at+1.5,.2)
    for j,m in enumerate([ch[2]+12,ch[3]+12,ch[2]+12,ch[1]+12]): piano(m,at+j*.5,.13)
drum(22.6,.5,38)
# 26-32 the work: drive
for i,ch in enumerate([Gm,Bb,C]):
    at=26+i*2; strings([m+12 for m in ch],at,2,.36,2300,.25,.6,(.9,1.25)); strings(ch,at,2,.38,1500,.2,.6)
    for k in range(16): pulse(ch[0]+[0,7,12,7][k%4],at+k*.125,.12+.02*i)
    for b,g in [(0,.55),(.75,.25),(1,.4),(1.5,.3)]: drum(at+b,g+.05*i)
air(32,2.6,.2)
for k in range(12): drum(31+k/12,.06+.03*k)
# 32-38 the race, given back: D major, horn theme
D,G,A,Bm=[50,57,62,66],[43,55,59,62],[45,52,57,61],[47,54,59,62]
drum(32,.8,38)
for i,ch in enumerate([D,G,A]):
    at=32+i*2; strings([m+12 for m in ch],at,2,.42,2600,.3,.7); strings(ch,at,2,.44,1500,.2,.7)
    for k in range(16): pulse(ch[0]+[0,7,12,7][k%4],at+k*.125,.13)
    for b,g in [(0,.6),(1,.4),(1.5,.3)]: drum(at+b,g)
for at,m,d in [(32,62,1),(33,66,.5),(33.5,69,1.5),(35,67,.5),(35.5,66,.5),(36,64,1),(37,69,1)]: horn(m,at,d,.19)
air(38,2,.2)
for k in range(12): drum(37+k/12,.06+.035*k)
# 38-46 title
drum(38,1,36); strings([38,50,57,62,66],38,5.6,.6,1500,.12,2.2,(1.1,.55)); strings([69,74,78,81],38,5,.34,3000,.4,2.4,(1,.5))
for at,m,d in [(38,74,2),(40,73,.5),(40.5,69,1),(41.5,74,2)]: horn(m-12,at,d,.2)
for at,m in [(42,78),(42.5,74),(43,69),(44,74)]: piano(m,at,.2)
# hall
N=1<<int(np.ceil(np.log2(n+3*SR)))
for c in range(2):
    t=T(3); ir=rng.normal(0,1,len(t))*np.exp(-t/.62)*np.clip(t/.012,0,1); ir=lp(ir,4200); ir/=np.sqrt((ir**2).sum())*1.7
    wet[:,c]=np.fft.irfft(np.fft.rfft(wet[:,c],N)*np.fft.rfft(ir,N),N)[:n]
mix=(dry+wet)[:LEN*SR]; t=np.arange(len(mix))/SR; mix*=np.clip((LEN-t)/1.8,0,1)[:,None]
X=np.fft.rfft(mix,axis=0); q=np.fft.rfftfreq(len(mix),1/SR); X*=((q/28)**4/(1+(q/28)**4))[:,None]; mix=np.fft.irfft(X,len(mix),axis=0)
mix/=np.percentile(abs(mix),99.9); mix=np.tanh(mix*.95); mix*=.89/abs(mix).max()
R=lambda a,b:round(20*np.log10(np.sqrt((mix[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
for k,a,b in [('night',0,6),('race',7,11),('after',11.6,14),('evidence',14,26),('work',26,32),('given back',32,38),('title',38,43)]: print(k,R(a,b),'dB')
print('peak',round(abs(mix).max(),2),'near-clip samples',int((abs(mix)>.885).sum()))
w=wave.open('film.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
