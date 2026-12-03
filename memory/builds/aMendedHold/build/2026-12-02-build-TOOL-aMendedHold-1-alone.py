# **Serves:** research TOOL-aMendedHold-1
# **Caused-by:** TOOL-aDietedBar-1
# Usage: python <this> <outdir> [leg name ...]; with no name, the 30 `fail` rows of the aDietedBar alone table. Appends <outdir>/alone.tsv and writes one log per leg.
import json,subprocess,sys,time,os
S=sys.argv[1]; names=sys.argv[2:]
if not names:
    for ln in open('memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.tsv',encoding='utf8'):
        p=ln.rstrip('\n').split('\t')
        if len(p)>1 and p[1]=='fail': names.append(p[0])
legs={l['name']:l for l in json.load(open('tools/gate-legs.json',encoding='utf8'))}
os.makedirs(S,exist_ok=True)
out=open(S+'/alone.tsv','a',encoding='utf8')
env=dict(os.environ,GATE_SELFTESTS='1',GATE_FULL='1')
for k in names:
    l=legs[k]; argv=[a.replace('{prefix}','tools') for a in l['argv']]
    t=time.time(); log=open(S+'/'+l['tag']+'.log','wb')
    try:
        rc=subprocess.run(argv,stdout=log,stderr=subprocess.STDOUT,timeout=l.get('ceiling',300),env=env).returncode
        st={0:'ok',77:'refused'}.get(rc,'fail')
    except subprocess.TimeoutExpired: rc=124; st='timeout'
    out.write(f"{k}\t{st}\t{rc}\t{time.time()-t:.1f}\t{l.get('ceiling')}\t{l['tag']}\n"); out.flush()
