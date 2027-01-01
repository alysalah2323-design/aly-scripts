# s9459 - S9459-CamFade-US500-Eve (2 Jan 2027, real-cost search, Aly 01:35: 3 more for the assets with few scripts).
# Idea: S/R fade at yesterday's Camarilla H3 / L3: price pokes above H3 and the 30m candle closes back below -> sell
# (mirror at L3 -> buy). Once a day, candles closing 16:00-20:00 Cairo. Stop 2.0 x ATR14, target 2.0R, max 240 min (~3.5 h).
# REAL cost (real spread + 0.02R): 2y +15.9R 2.4/wk, Exness 6y +25.9R (halves +, no-top-5 +), unseen 2016-2020 +34.8R (3 of 5 years +).
# Note: the 60m versions are ~0, so the edge is thin - the BIG lab decides.
import numpy as np

NAME = "S9459-CamFade-US500-Eve"
TF_MIN = 30
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def _day(b,tf): return (b["time"]+tf*60+7200)//86400

def _cm(b,tf):  return ((b["time"]+tf*60+7200)%86400)//60

def camarilla(b,tf,mode="break",k=4,w0=0,w1=720):
    """yesterday's H/L/C -> H3/L3 (k=3) or H4/L4 (k=4). break: close beyond -> with it; fade: poke beyond H3/L3 and close back -> against."""
    d=_day(b,tf); cm=_cm(b,tf); c=b["close"]; H=b["high"]; L=b["low"]; n=len(c); s=np.zeros(n,np.int8)
    cur=None; ph=pl=pc=None; dh=-1e18; dl=1e18; done=False
    f={3:1.1/4,4:1.1/2}[k]
    for i in range(n):
        if d[i]!=cur:
            if cur is not None: ph,pl,pc=dh,dl,c[i-1]
            cur=d[i]; dh=-1e18; dl=1e18; done=False
        if ph is not None and w0*60<cm[i]<=w1*60 and not done:
            r=(ph-pl)*f; up=pc+r; dn=pc-r
            if mode=="break":
                if c[i]>up and c[i-1]<=up: s[i]=1; done=True
                elif c[i]<dn and c[i-1]>=dn: s[i]=-1; done=True
            else:
                if H[i]>up and c[i]<up: s[i]=-1; done=True
                elif L[i]<dn and c[i]>dn: s[i]=1; done=True
        dh=max(dh,H[i]); dl=min(dl,L[i])
    return s


def signals_series(d):
    c = np.asarray(d["close"], float); s = np.zeros(len(c), np.int8)
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("US500"):
        return s
    if d.get("time") is None:
        return s
    tf = int(d.get("tf", TF_MIN) or TF_MIN)
    b = {k: np.asarray(d[k]) for k in ("time", "open", "high", "low", "close")}
    s = camarilla(b, tf, **{'mode': 'fade', 'k': 3, 'w0': 16, 'w1': 20}).astype(np.int8)
    h = ((np.asarray(d["time"], dtype="int64") + tf * 60 + 7200) // 3600) % 24
    s[((h >= 12) & (h < 16)) | (h >= 20)] = 0      # SMALL open hours only
    return s
