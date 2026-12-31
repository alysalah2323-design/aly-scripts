# GATE: must print "GATE PASS" for every new script BEFORE it is pushed to GitHub.
# Checks the script the way the bots will really run it (adapter fields, timeframe, signals, hours).
import sys,importlib,numpy as np,glob,os,re,json,datetime as dt,warnings,traceback;warnings.filterwarnings("ignore")
REPO="/home/claude/aly-scripts/scripts"
sys.path.insert(0,REPO); sys.path.insert(0,"/home/claude/DATA"); sys.path.insert(0,"/home/claude/VPS_SCRIPTS")
import backtest_tv as B, tvlib
B.CACHE="/home/claude/DATA/cache_live"
TFS={15:"M15",30:"M30",60:"H1",120:"H2",240:"H4"}
items=json.load(open(f"{REPO}/tested_big.json"))["items"]
want=sys.argv[1:]   # names or prefixes, e.g. S9449 ; empty = all S94xx (not MTF)
files={}
for f in glob.glob(f"{REPO}/s9*.py"):
    m=re.search(r'^NAME\s*=\s*["\']([^"\']+)',open(f).read(),re.M)
    if m: files[m.group(1)]=f
bad=0; n=0
for it in items:
    nm,a=it["name"],it["asset"]
    if "MTF" in nm or not nm.startswith("S94"): continue
    if want and not any(nm.startswith(w) for w in want): continue
    n+=1; why=[]
    f=files.get(nm)
    if not f: print(f"FAIL {nm:34s} {a:8s} no file in scripts/ with this NAME"); bad+=1; continue
    try:
        mod=importlib.import_module(os.path.basename(f)[:-3])
        for k in ("TF_MIN","SL_ATR","signals_series"):
            if not hasattr(mod,k): why.append(f"missing {k}")
        tf=getattr(mod,"TF_MIN",None)
        if tf not in TFS: why.append(f"TF_MIN {tf} not in 15/30/60/120/240")
        if why: raise ValueError("; ".join(why))
        bars=B.resample(B.load_m1(a),tf)
        d={k:bars[k] for k in ["time","open","high","low","close","volume"]}; d["tf"]=tf; d["symbol"]=a
        s=np.asarray(mod.signals_series(d)); t=np.asarray(d["time"])
        last=t[-1]; win=t>=last-120*86400
        idx=np.nonzero(s[win])[0]; wk=len(idx)/(120/7)
        hrs=[dt.datetime.utcfromtimestamp(int(x)+tf*60+7200).hour for x in t[win][idx]] if len(idx) else []
        out=sum(1 for h in hrs if 12<=h<16 or h>=20)
        if len(idx)==0: why.append("NO signals in last 120 days")
        # adapter path on the last signal (same as the bot: ATR*SL_ATR or own sl_series)
        if len(idx):
            i=np.nonzero(s)[0][-1]+1; dd={k:(v[:i] if isinstance(v,np.ndarray) else v) for k,v in d.items()}
            sg=int(mod.signals_series(dd)[-1]); a14=float(tvlib.atr(dd["high"],dd["low"],dd["close"],14)[-1])
            sl=a14*float(mod.SL_ATR)
            if hasattr(mod,"sl_series"):
                own=float(np.asarray(mod.sl_series(dd))[-1]); sl=own if np.isfinite(own) and own>0 else sl
            if sg==0: why.append("signal disappears when cut at the signal bar (repaint)")
            if not (np.isfinite(sl) and sl>0): why.append("stop size not valid")
        if hrs and out/len(hrs)>0.2: why.append(f"{out}/{len(hrs)} signals in SMALL closed hours")
        new=it.get("added","")>="2026-12-31"
        if new and wk<2: why.append(f"only {wk:.1f} signals/week (rule: 2+)")
        tag="FAIL" if why else "PASS"; bad+=bool(why)
        print(f"{tag} {nm:34s} {a:8s} {TFS[tf]} {wk:4.1f}/wk last120d  {'; '.join(why)}")
    except Exception as e:
        bad+=1; print(f"FAIL {nm:34s} {a:8s} ERROR {str(e)[:90]}")
print(f"\nchecked {n}, failed {bad}"); print("GATE PASS" if bad==0 and n>0 else "GATE FAIL")
