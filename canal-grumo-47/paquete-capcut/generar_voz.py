"""Narracion + subtitulos. Uso: python3 generar_voz.py CARPETA_DEL_MODELO CARPETA_SALIDA"""
import sys,glob,re,json,subprocess,numpy as np,soundfile as sf,sherpa_onnx as so
D,O=sys.argv[1],sys.argv[2]
# (texto en pantalla, pausa despues en s, lectura si difiere)
T=[("Son las dos de la mañana.",.35),("Dijiste: un video más y me duermo.",.45),("Eso fue hace tres horas.",1.0),
("En 1963, un joven de 17 años llevó eso al extremo.",.4,"En mil novecientos sesenta y tres, un joven de diecisiete años llevó eso al extremo."),
("Pasó once días sin dormir.",.5),("Doscientas sesenta y cuatro horas.",1.0),
("Hoy vas a ver qué le pasó a su mente.",.4),("Y qué le está pasando a la tuya.",1.3),
("Hora 17.",.8,"Hora diecisiete."),("Te levantaste a las seis de la mañana y son las once de la noche.",.4),("Sientes que estás bien.",.5),
("Pero tu rendimiento ya se parece al de alguien con 0,05 por ciento de alcohol en la sangre.",1.1,"Pero tu rendimiento ya se parece al de alguien con cero coma cero cinco por ciento de alcohol en la sangre."),
("Hora 24.",.8,"Hora veinticuatro."),("Ahora se parece a 0,10.",.4,"Ahora se parece a, cero coma diez."),
("En casi todo Estados Unidos, el límite para manejar es 0,08.",.6,"En casi todo Estados Unidos, el límite para manejar es cero coma cero ocho."),
("No tomaste una sola copa.",.4),("Solo te faltó dormir.",1.2),
("Entonces haces lo que hacemos todos.",.5),("Café.",1.0),("Pero el café tiene un truco.",.5),
("Mientras estás despierto, en tu cerebro se acumula una sustancia llamada adenosina.",.45),
("Es como la cuenta de un restaurante: no deja de crecer.",.7),("La cafeína bloquea el aviso.",.35),("Por eso te sientes despierto.",.4),
("Pero la adenosina sigue ahí, esperando.",.8),("El café no paga la cuenta.",.4),("Solo esconde el recibo.",1.4),
("Día tres.",.8),("El joven se llamaba Randy Gardner.",.4,"El joven se llamaba Rándi Gárdner."),("Dos amigos se turnaban para mantenerlo despierto.",.5),
("Llegaron las náuseas.",.4),("Después, los olvidos.",.7),("Su cuerpo parecía sano.",.4),("Pero cada hora estaba más irritable.",1.2),
("Día once.",.6,"El día once."),("Hora 264.",.8,"Hora doscientas sesenta y cuatro."),("Randy seguía con los ojos abiertos, pero su mente apenas funcionaba.",.5,"Rándi seguía con los ojos abiertos, pero su mente apenas funcionaba."),
("Porque estar despierto no es lo mismo que estar presente.",1.3),
("Ahora piensa.",.5),("Después de once días sin dormir, ¿cuánto durmió?",.6),("¿Catorce horas?",.5),("¿Tres días?",.5),("¿Once días?",3.0),
("Poco más de catorce horas.",.5),("Y despertó casi normal.",1.1),("Parecía que no había pasado nada.",.6),
("Pero décadas después sufrió un insomnio severo.",.5),("Él culpaba al experimento.",.4),("La ciencia no puede confirmarlo con un solo caso.",.8),
("Guinness dejó de registrar este récord por el peligro.",.4,"Guínes dejó de registrar este récord por el peligro."),("Así que no lo intentes.",1.2),
("Dormir no es perder el tiempo.",.5),("Es pagar la cuenta antes de que crezca.",1.2),("Ahora mira la hora.",.6),("¿Cuánto llevas despierto?",1.5)]
m=glob.glob(D+"/*.onnx")[0]
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=m,tokens=D+"/tokens.txt",data_dir=D+"/espeak-ng-data",length_scale=1.18),num_threads=2)))
def f(t):
    ms=round(t*1000);return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
def partir(s):
    w=s.split();n=-(-len(w)//5);r=[];i=0
    for k in range(n):
        c=-(-(len(w)-i)//(n-k));r.append(" ".join(w[i:i+c]));i+=c
    return r
A=[];t=.4;srt=[];tim=[];sr=tts.sample_rate;A.append(np.zeros(int(.4*sr)))
for e in T:
    a=np.array(tts.generate(e[2] if len(e)>2 else e[0],sid=0,speed=1.0).samples)
    nz=np.where(abs(a)>.003)[0];a=a[max(0,nz[0]-int(.06*sr)):nz[-1]+int(.08*sr)]
    a=a*(.09/np.sqrt(np.mean(a**2)));k=int(.01*sr);a[:k]*=np.linspace(0,1,k);a[-k:]*=np.linspace(1,0,k)
    d=len(a)/sr;tim.append([e[0],round(t,2),round(t+d,2)]);P=partir(e[0]);L=[len(p)+2 for p in P];x=t
    for p,l in zip(P,L):
        y=x+d*l/sum(L);srt.append((x,y,p));x=y
    A+=[a,np.zeros(int(e[1]*1.25*sr))];t=sum(map(len,A))/sr
sf.write(O+"/voz.wav",np.concatenate(A),sr)
open(O+"/subtitulos.srt","w",encoding="utf-8").write("\n".join(f"{i}\n{f(a)} --> {f(b)}\n{p}\n" for i,(a,b,p) in enumerate(srt,1)))
json.dump(tim,open(O+"/tiempos.json","w"),ensure_ascii=False,indent=0)
print("duracion",round(t,1),"subtitulos",len(srt))
