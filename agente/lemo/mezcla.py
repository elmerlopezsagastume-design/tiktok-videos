"""film.json + events.json + voice/ -> out/mix.wav (música original por ánimo, efectos y voz). Uso: LIB=... $PY mezcla.py <proyecto>
Eventos en window.EV: cut, paper, ring, hit, tick, pop, coin, rewind(d), silencio(d: apaga la música)"""
import os,sys,json,numpy as np,soundfile as sf
P=os.path.abspath(sys.argv[1])+"/"; sys.path.insert(0,os.environ["LIB"])
from core.audio import sampler as S, sfx as X
SR=X.SR; F=json.load(open(P+"film.json")); EV=json.load(open(P+"events.json"))["ev"]; G=json.load(open(P+"guion.json")); DUR=F["dur"]
N=int((DUR+1)*SR); mus=np.zeros((N,2)); fx=np.zeros((N,2)); vo=np.zeros(N); S.seed(int(DUR*100)); rng=np.random.default_rng(4)
def m(i,p,at,d,v,g,pan=0,**k): X.add(mus,S.note(i,p,d,vel=v,**k),at,g,pan)
A=dict(
 documental=dict(ch=[["D3","A3","F3","A3"],["D3","Bb3","F3","Bb3"],["D3","G3","Bb3","G3"],["E3","A3","C#4","A3"]],b=["D2","Bb2","G2","A2"],paso=.25,bar=2.0,pad=.12),
 alegre=dict(ch=[["C4","E4","G4","E4"],["A3","C4","E4","C4"],["F3","A3","C4","A3"],["G3","B3","D4","B3"]],b=["C3","A2","F2","G2"],paso=.25,bar=1.5,pad=.05),
 chip=dict(ch=[["C5","E5","G5","E5"],["G4","B4","D5","B4"],["A4","C5","E5","C5"],["F4","A4","C5","A4"]],b=["C3","G2","A2","F2"],paso=.1875,bar=1.5,pad=0),
 tierno=dict(ch=[["G3","B3","D4","B3"],["E3","G3","B3","G3"],["C3","E3","G3","E3"],["D3","F#3","A3","F#3"]],b=["G2","E2","C2","D2"],paso=.5,bar=3.0,pad=.18))[{"ragtime":"alegre"}.get(G.get("animo"),G.get("animo","documental"))]
CHIP=G.get("animo")=="chip"
if CHIP:  # consola de 16 bits: pulsos, triángulo y ruido con eco (para pixel-rpg)
    hz=lambda p:440*2**(({"C":0,"D":2,"E":4,"F":5,"G":7,"A":9,"B":11}[p[0]]+("#" in p)-("b" in p)+12*(int(p[-1])+1)-69)/12)
    def m(i,p,at,d,v,g,pan=0,**k):
        d=min(d,.17) if g>.32 else .36; tt=np.arange(int(d*SR))/SR; ph=(hz(p)*tt)%1
        x=(np.where(ph<(.25 if n%8<4 else .5),1,-1)*.5 if g>.32 else np.round((4*np.abs(ph-.5)-1)*7)/7*1.3)*np.exp(-tt/(d*.6))*np.minimum(1,(d-tt)/.01)
        for k2,e in enumerate((1,.35,.14) if g>.32 else (1,)): X.add(mus,X.hp(x,60)*v*e*.3,at+k2*.28,1,pan*(1-2*(k2%2)))
        if n%4==2 and g>.32: h=rng.choice([-1.,1.],int(.04*SR)); X.add(mus,h*np.exp(-np.arange(len(h))/SR/.012)*.07,at,1)
t=0;n=0
if G.get("animo")=="ragtime":  # banda de los años 30 a 120 pulsos por minuto: piano stride, tuba, clarinete y madera (para rubber-hose)
    CH=[("C2","G2",["E4","G4","C5"]),("A2","E2",["E4","G4","C#5"]),("D2","A2",["F#4","A4","C5"]),("G2","D2",["F4","B4","D5"]),("C2","E2",["E4","G4","C5"]),("E2","C2",["E4","G4","Bb4"]),("F2","C2",["F4","A4","C5"]),("G2","C2",["E4","G4","C5"])]
    ME=[[(0,"E5"),(.5,"G5"),(.75,"E5"),(1.25,"G5"),(1.5,"A5")],[(0,"G5"),(.75,"E5"),(1.0,"C#5"),(1.5,"E5")],[(0,"F#5"),(.5,"A5"),(.75,"F#5"),(1.25,"D5"),(1.5,"F#5")],[(0,"F5"),(.5,"D5"),(.75,"B4"),(1.25,"D5"),(1.5,"G5")],
        [(0,"C6"),(.25,"B5"),(.5,"C6"),(1.0,"G5"),(1.5,"E5")],[(0,"G5"),(.75,"Bb5"),(1.0,"G5"),(1.5,"E5")],[(0,"A5"),(.5,"F5"),(.75,"A5"),(1.25,"C6"),(1.5,"A5")],[(0,"G5"),(.5,"E5"),(.75,"D5"),(1.0,"C5")]]
    for k in range(int((DUR-.5)//2)+1):
        b0,b1,tri=CH[k%8]; B=k*2.0
        for d,p in((0,b0),(1,b1)): m("tuba_stac",p,B+d,.4,.7,.5,-.15); m("upright",p[0:-1]+str(int(p[-1])+1),B+d,.45,.6,.35,-.1)
        for d in(.5,1.5):
            for p in tri: m("upright",p,B+d,.22,.5,.2,.15)
        for d,p in ME[k%8]: m("clarinet_stac" if (k//8)%2==0 else "upright",p,B+d+(.02 if d%.5 else 0),.3,.6,.34 if (k//8)%2==0 else .42,.25)
        for d in(0,.5,1,1.5): X.add(mus,X.hp(rng.standard_normal(int(.05*SR)),5000)*np.exp(-np.arange(int(.05*SR))/SR/.014)*(.05 if d%1 else .025),B+d)
    t=DUR
while t<DUR-.5:
    k=int(t//A["bar"]); ch=A["ch"][k%4]; cre=.8+.35*t/DUR
    m("cellos_pizz",ch[n%4],t,.9,min(1,.5*cre*(1.25 if n%4==0 else .85)),.34,-.25 if n%2 else .25)
    if abs(t-k*A["bar"])<1e-6:
        m("cellos_pizz",A["b"][k%4],t,1.6,.75,.3)
        if not CHIP:
         for j,p in enumerate((A["b"][k%4],ch[0],ch[2])): m("cellos",p,t,A["bar"]+.3,.4,A["pad"],(-.3,.3,0)[j],attack=.3,release=.5)
    t=round(t+A["paso"],6); n+=1
g=np.ones(N)
def paper(): d=.28; x=X.bp(rng.standard_normal(int(d*SR)),1400,7500); tt=np.arange(len(x))/SR; return X.norm(x*np.exp(-tt/.06)*(1+.6*np.sin(tt*190)))
def shutter(): a=X.click(.8); z=np.zeros(int(.16*SR)); z[:len(a)]+=a; b=X.click(.6); s=int(.07*SR); z[s:s+len(b)]+=b*.7; return z
def pencil(d=.5): x=X.bp(rng.standard_normal(int(d*SR)),2200,6500); tt=np.arange(len(x))/SR; return X.norm(x*(.6+.4*np.sin(tt*60))*np.sin(np.pi*tt/d)**.5)
def pop(): tt=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*(420*tt+2600*tt*tt))*np.exp(-tt/.025)
def coin(): tt=np.arange(int(.32*SR))/SR; f=np.where(tt<.07,988,1319); return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-np.maximum(0,tt-.07)/.08)*.4
def boing(): tt=np.arange(int(.35*SR))/SR; return np.sin(2*np.pi*np.cumsum(170+260*tt/.35+40*np.sin(2*np.pi*22*tt))/SR)*np.exp(-tt/.11)
def wood(): tt=np.arange(int(.08*SR))/SR; return (np.sin(2*np.pi*880*tt)+.5*np.sin(2*np.pi*1330*tt))*np.exp(-tt/.014)
def rew(d): tt=np.arange(int(d*SR))/SR; f=300+1700*(tt/d)**1.5; return X.norm((np.sin(2*np.pi*np.cumsum(f)/SR)*.25+X.bp(rng.standard_normal(len(tt)),500,3500)*.5*(np.sin(2*np.pi*14*tt)>0))*np.sin(np.pi*tt/d)**.4)
for e in EV:
    k,at=e["type"],max(0,e["t"])
    if k=="silencio": a=int(at*SR); g[a:a+int(e.get("d",1.5)*SR)]=.06
    elif k=="rewind": X.add(fx,rew(e.get("d",2)),at,.20)
    else:
        q={"cut":(shutter,.22),"paper":(paper,.3),"ring":(pencil,.13),"hit":(lambda:X.thump(1,48),.7),"tick":(lambda:X.click(1.2),.13),"pop":(pop,.22),"coin":(coin,.16),"boing":(boing,.2),"wood":(wood,.18),"ding":(X.ding,.2)}.get(k)
        if q: X.add(fx,q[0](),at,q[1])
k=int(.3*SR); g=np.convolve(g,np.ones(k)/k,"same")
for l in F["lines"]: x,_=sf.read(P+f"voice/{l['id']}.wav"); s=int(l["t"]*SR); vo[s:s+len(x)]+=x
vo=X.hp(X.compress(vo/np.abs(vo).max(),.22,3.2),75); rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean())
w=int(.12*SR); env=np.convolve(np.abs(vo),np.ones(w)/w,"same"); duck=1-.6*np.clip(env/(env.max()*.12),0,1); w=int(.15*SR); duck=np.convolve(duck,np.ones(w)/w,"same")
mus*=rms(vo)*(.38 if CHIP else .55)/rms(mus.ravel()); out=mus*(duck*g)[:,None]+fx+vo[:,None]; z=int(1.0*SR); e0=int(DUR*SR); out[e0-z:e0]*=np.linspace(1,0,z)[:,None]; out=out[:e0]; out/=np.abs(out).max()/.95
os.makedirs(P+"out",exist_ok=True); sf.write(P+"out/mix.wav",out,SR); print("MEZCLA LISTA")
