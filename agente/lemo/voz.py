"""guion.json -> voice/*.wav + film.json (subtítulos sincronizados por palabra). Uso: $PY voz.py <proyecto>
guion.json: {"voz":"es-MX-JorgeNeural","velocidad":"+11%","animo":"alegre|documental|tierno",
 "lineas":[{"id":"l01","pausa":0.35,"partes":[["lo que se dice, números en letras","lo que se lee"], ...]}, ...]}"""
import certifi,os,sys,json,asyncio,subprocess,re
ca=os.path.expanduser("~/.ccr/ca-bundle.crt")
if os.path.exists(ca): certifi.where=lambda:ca
import edge_tts,numpy as np,soundfile as sf
P=os.path.abspath(sys.argv[1])+"/"; SR=48000; G=json.load(open(P+"guion.json")); os.makedirs(P+"voice",exist_ok=True)
nw=lambda s:len(re.findall(r"\w+",s))
async def say(i,text):
    for k in range(5):
        try:
            a=b"";w=[]
            async for c in edge_tts.Communicate(text,G["voz"],rate=G.get("velocidad","+11%"),boundary="WordBoundary",proxy=os.environ.get("HTTPS_PROXY")).stream():
                if c["type"]=="audio": a+=c["data"]
                elif c["type"]=="WordBoundary": w.append((c["offset"]/1e7,c["text"]))
            open(P+f"voice/{i}.mp3","wb").write(a); return w
        except Exception as e: print("reintento",i,str(e)[:90]); await asyncio.sleep(3)
    raise SystemExit("SIN VOZ: "+i)
async def main():
    t=.35; out=[]
    for l in G["lineas"]:
        i=l["id"]; dicho=[p[0] for p in l["partes"]]; w=await say(i," ".join(dicho))
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",P+f"voice/{i}.mp3","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout,"<f4")
        h=480; r=np.array([np.abs(x[k:k+h]).max() for k in range(0,len(x),h)])>.006; keep=np.ones(len(r),bool); k=0
        while k<len(r):
            if r[k]: k+=1; continue
            e=k
            while e<len(r) and not r[e]: e+=1
            lim=1 if k==0 or e==len(r) else 40
            if e-k>lim: keep[k+lim:e]=False
            k=e
        y=np.concatenate([x[k*h:(k+1)*h] for k in range(len(r)) if keep[k]]); D=len(y)/SR; sf.write(P+f"voice/{i}.wav",y,SR)
        m=lambda q:float(keep[:int(q*SR/h)].sum()*h/SR); st=[]; c=0
        for p in dicho:
            s=0; at=w[-1][0]
            for q in w:
                if s>=c: at=q[0]; break
                s+=nw(q[1])
            st.append(m(at)); c+=nw(p)
        cues=[dict(t0=round(t+st[n],3),t1=round(t+(st[n+1] if n+1<len(st) else D+.18),3),text=p[1]) for n,p in enumerate(l["partes"])]
        out.append(dict(id=i,t=round(t,3),d=round(D,3),cues=cues)); t+=D+l.get("pausa",.35)
    json.dump(dict(dur=round(t,2),lines=out),open(P+"film.json","w"),ensure_ascii=False,indent=1); print("DURACION",round(t,2))
asyncio.run(main())
