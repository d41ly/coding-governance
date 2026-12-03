# **Serves:** research TOOL-aDietedBar-1
# **Caused-by:** TOOL-aDietedBar-3
# Usage: python <this> <dir holding a2-run/, a copy of the run's gate-run record>; appends alone.tsv there.
import json,glob,subprocess,sys,time,os,collections
S=sys.argv[1]
recs=collections.defaultdict(list)
for f in glob.glob(S+'/a2-run/*.leg'):
    p=open(f,encoding='utf8').read().rstrip('\n').split('\t'); recs[p[0]].append((int(p[4]),p[1],float(p[3])))
red={k:max(d for _,_,d in v) for k,v in recs.items() if sorted(v)[-1][1]!='ok'}
OWNER={'routed commits name a specced unit','portability (shell lines only shrink)','shell hygiene (a quoting hazard)','slow suites carry the opt-in block','roles catalogue','writing practice (records and units)','instruction envelopes'}
legs={l['name']:l for l in json.load(open('tools/gate-legs.json',encoding='utf8'))}
todo=sorted((d,k) for k,d in red.items() if k not in OWNER and d<1000)
os.makedirs(S+'/alone',exist_ok=True)
out=open(S+'/alone.tsv','a',encoding='utf8')
env=dict(os.environ,GATE_SELFTESTS='1',GATE_FULL='1')
for d,k in todo:
    l=legs[k]; argv=[a.replace('{prefix}','tools') for a in l['argv']]
    t=time.time(); log=open(S+'/alone/'+l['tag']+'.log','wb')
    try:
        rc=subprocess.run(argv,stdout=log,stderr=subprocess.STDOUT,timeout=l.get('ceiling',300),env=env).returncode; st='ok' if rc==0 else 'fail'
    except subprocess.TimeoutExpired: rc=124; st='timeout'
    out.write(f"{k}\t{st}\t{rc}\t{time.time()-t:.1f}\t{l.get('ceiling')}\t{d:.0f}\n"); out.flush()
