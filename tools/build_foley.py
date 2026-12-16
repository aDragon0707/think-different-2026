import numpy as np
from scipy import signal
from scipy.io import wavfile
N=48000
rng=np.random.default_rng(84)
a=np.zeros((2932800,2))
def noise(t,d,peak,lo,hi,attack,tail,p=0,pulse=None):
    n=round(d*N); time=np.arange(n)/N
    v=signal.sosfilt(signal.butter(2,[lo,hi],btype='band',fs=N,output='sos'),rng.standard_normal(n))
    v/=max(np.max(abs(v)),1e-8)
    v*=peak*np.minimum(time/attack,1)*np.maximum(1-time/d,0)**tail
    if pulse: v*=.61+.39*np.sin(2*np.pi*time*pulse+.6)**2
    i=round(t*N); a[i:i+n]+=v[:,None]*[1-p,1+p]
def tone(t,d,peak,hz,slope,decay,p=0):
    n=round(d*N); q=np.arange(n)/N
    v=peak*np.sin(2*np.pi*(q*hz+q*q*slope/2))*np.minimum(q/.009,1)*np.minimum((d-q)/.045,1)*np.exp(-q*decay)
    i=round(t*N); a[i:i+n]+=v[:,None]*[1-p,1+p]
# Box: material first, then contact. Let the rocket enter as a short J-cut.
noise(28.12,.31,.066,560,3400,.019,1.65,-.13,21)
noise(28.36,.27,.072,200,1400,.007,3,.12,18)
tone(28.36,.19,.025,104,-64,24,.10)
noise(29.55,1.67,.073,34,143,.31,1.53,.02)
tone(29.62,.92,.021,51,-12,2)
# Two touches against envelope, leaving the words unlayered except for the very quiet first scrape.
noise(50.74,.53,.087,630,4200,.04,1.3,-.09,12)
noise(51.11,.41,.059,310,3800,.024,1.3,.12,24)
# Moving head decelerates, then a dry physical stop. No cinematic blast on the title.
noise(54.13,.78,.089,166,1510,.13,1.2,.04,34)
tone(54.26,.59,.026,122,-30,1.5,.04)
noise(54.94,.18,.12,310,4200,.006,3.3,.10)
tone(54.94,.22,.044,251,-33,23,.10)
wavfile.write('foley.wav',N,a.astype('float32'))
