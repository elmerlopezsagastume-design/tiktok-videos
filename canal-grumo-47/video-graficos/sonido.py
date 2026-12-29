"""Musica y efectos originales (sintetizados) + voz. Uso: python3 sonido.py voz.mp3 salida.wav"""
import numpy as np,subprocess,sys,soundfile as sf
SR=44100;D=185.2;n=int(D*SR);t=np.arange(n)/SR;rng=np.random.default_rng(3)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4');voz=np.zeros(n);voz[:min(n,len(v))]=v[:n]
f=lambda m:440*2**((m-69)/12)
# acordes de 8 s, tono menor; al final, mayor
ac=[(45,52,57,60),(41,48,57,60),(43,50,55,58),(40,47,56,59)];mus=np.zeros((n,2))
for k in range(24):
    c=ac[k%4] if k<21 else [(45,52,57,61),(42,49,57,61),(45,52,57,64)][k-21]
    a=int(max(0,k*8-1.5)*SR);b=min(n,int((k*8+9.5)*SR))
    if a>=n:break
    q=t[a:b]-t[a];e=np.minimum(1,q/2)*np.minimum(1,(q[-1]-q)/2)
    for j,m in enumerate(c):
        for ch,d in((0,-.12),(1,.12)):
            w=sum(np.sin(2*np.pi*(f(m)+d)*h*q+j+h)/h**2.1 for h in range(1,6));mus[a:b,ch]+=w*e*(.05 if j else .075)*(1+.2*np.sin(q*.9+j))
sfx=np.zeros(n)
def pon(x,s,g=1):
    i=int(x*SR);m=min(len(s),n-i);sfx[i:i+m]+=s[:m]*g
q=np.arange(int(2.6*SR))/SR
golpe=np.sin(2*np.pi*(38*q+9*(1-np.exp(-q*9))))*np.exp(-q*2.4)+rng.normal(0,.12,len(q))*np.exp(-q*22)
lat=np.sin(2*np.pi*52*q[:9000])*np.exp(-q[:9000]*26)
tic=np.sin(2*np.pi*2300*q[:2500])*np.exp(-q[:2500]*70)
def sub(d):
    u=np.arange(int(d*SR))/SR;r=rng.normal(0,1,len(u));r=np.convolve(r,np.ones(12)/12,'same');return r*(u/d)**3*.5
def wh():
    u=np.arange(int(.4*SR))/SR;r=np.convolve(rng.normal(0,1,len(u)),np.ones(25)/25,'same');return r*np.sin(np.pi*u/.4)**2
for x in(28.4,45.3,95.15,117.9):pon(x-1.2,sub(1.2),.35);pon(x,golpe,.75)
pon(17.6,golpe,.45);pon(145.7,golpe,.5);pon(166.6,golpe,.5);pon(175.8,golpe,.45);pon(56.6,golpe,.3)
for x in np.arange(6,8.2,.12):pon(x,tic,.10)
for x in np.arange(15.2,18.6,.1):pon(x,tic,.08)
for x in np.arange(28,28.4,.05):pon(x,tic,.12)
for x in np.arange(117.4,117.9,.04):pon(x,tic,.12)
for i,x in enumerate(np.arange(141.7,145.4,.5)):pon(x,tic,.22)
for x in np.arange(158,165,1.):pon(x,tic,.1)
for x in np.arange(179,181,.5):pon(x,tic,.12)
for x in np.arange(120.8,131,.85):pon(x,lat,.5);pon(x+.2,lat,.32)
for x in(2.6,5.8,9,15.1,21,24.3,30.4,35.1,37.2,47.3,50.4,59.2,62.3,67.4,70,75.8,80.3,89,96.9,103.8,105.9,108.8,125.9,131.1,137.1,138.8,140.4,147.4,150.6,157.9,165.1,172.2,175,178.8):pon(max(0,x-.18),wh(),.4)
# baja la musica cuando hay voz
en=np.abs(voz);k=int(.05*SR);en=np.convolve(en,np.ones(k)/k,'same');ac_=np.convolve((en>.012).astype(float),np.ones(int(.5*SR))/int(.5*SR),'same');gan=1-.5*np.clip(ac_*1.5,0,1)
fa=np.minimum(1,t/1.5)*np.minimum(1,(D-t)/3)
mus*=(gan*fa*.62)[:,None];s=mus+(sfx*.5*(1-.35*np.clip(ac_,0,1)))[:,None]+voz[:,None]*.95
s=np.tanh(s*1.02)*.93;sf.write(sys.argv[2],s,SR);print('pico',abs(s).max(),'rms voz',np.sqrt((voz[en>.012]**2).mean()),'rms musica',np.sqrt((mus**2).mean()))
