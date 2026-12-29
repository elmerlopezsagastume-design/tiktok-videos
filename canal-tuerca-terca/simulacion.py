"""Panel FICTICIO de 100 personas. Las probabilidades son supuestos a criterio, no datos medidos.
Sirve para hallar puntos debiles del guion, no para predecir vistas."""
import random, statistics as st
# grupo: (personas, se detiene en gancho, [sigue tras escena 2..6], comenta, comparte, sigue canal) -- estas 3 si termina
G = {
 "Usa moto a diario":      (25,.72,[.90,.84,.92,.93,.82],.16,.20,.18),
 "Conductor novato":       (12,.78,[.92,.88,.93,.94,.90],.14,.22,.28),
 "Repartidor":             (13,.68,[.88,.80,.90,.92,.80],.16,.20,.16),
 "Experto o mecanico":     (10,.62,[.80,.78,.85,.88,.78],.35,.12,.10),
 "Curioso sin moto":       (20,.38,[.80,.68,.84,.84,.62],.04,.08,.08),
 "Joven que busca humor":  (12,.45,[.82,.58,.82,.86,.58],.08,.12,.10),
 "Familiar de motociclista":(8,.50,[.85,.78,.88,.90,.80],.08,.40,.08)}
assert sum(v[0] for v in G.values()) == 100
def panel(r, d=0):
    q=lambda p:r.random()<min(.99,max(0,p+d))
    viv=[0]*6; det={}; com=sha=seg=0
    for g,(n,h,s,c,h2,f) in G.items():
        fin=0; ini=0
        for _ in range(n):
            if not q(h): continue
            ini+=1; viv[0]+=1; ok=True
            for i,p in enumerate(s):
                if not q(p): ok=False;break
                viv[i+1]+=1
            if ok: fin+=1; com+=r.random()<c; sha+=r.random()<h2; seg+=r.random()<f
        det[g]=(n,ini,fin)
    return viv,det,com,sha,seg
R=random.Random(2027)
for nom,d in (("pesimista",-.10),("base",0),("optimista",.05)):
    X=[panel(R,d) for _ in range(5000)]
    m=lambda f:st.mean(map(f,X)); 
    rg=lambda f:(lambda a:(a[250],a[4749]))(sorted(map(f,X)))
    print(nom,"quedan por escena",[round(m(lambda x:x[0][i])) for i in range(6)],"terminan rango90",rg(lambda x:x[0][5]),
      "comentan/comparten/siguen",[round(m(lambda x:x[k]),1) for k in (2,3,4)])
    if d==0:
        for g in G: print("  ",g,G[g][0],"se detienen",round(m(lambda x:x[1][g][1]),1),"terminan",round(m(lambda x:x[1][g][2]),1))
