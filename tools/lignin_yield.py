# -*- coding: utf-8 -*-
"""木质素→芳烃单体 可复算脚手架。纯 stdlib,固定种子;报 p10/p50/p90(防 SID-F8)。参数占位非一手。"""
import json,random,statistics,os
def load():
    p=os.path.join(os.path.dirname(__file__),'..','data','params.example.json')
    return json.load(open(p,encoding='utf-8'))
def rng_range(rng,d,key):
    v=d[key]; return rng.uniform(v['min'],v['max']) if isinstance(v,dict) else v
def pct(xs,q):
    xs=sorted(xs); return xs[min(len(xs)-1,int(q*len(xs)))]
def SAMPLE(rng,d):
    conv=rng_range(rng,d,"conversion"); sel=rng_range(rng,d,"selectivity"); rec=rng_range(rng,d,"recovery")
    return 1000.0*conv*sel*rec

def VERDICT(o,d):
    tot=d["lignin_avail_mt"]*1000.0*(o["p50"]/1000.0)
    share=tot/ (d["btl_demand_mt"]*1000.0)*100
    return "占位参数下可回收单体 p50=%.0f kg/t；即便全量木质素(%.0f Mt/年)也只覆盖当前石化 BTX 需求(%.0f Mt)的约 %.0f%% —— 演示脚手架,非事实"%(o["p50"],d["lignin_avail_mt"],d["btl_demand_mt"],share)

def main():
    d=load(); rng=random.Random(d['seed'])
    xs=[SAMPLE(rng,d) for _ in range(d['n_monte'])]
    out={'p10':round(pct(xs,.10),3),'p50':round(pct(xs,.50),3),'p90':round(pct(xs,.90),3),'mean':round(statistics.mean(xs),3),'unit':d['unit'],'seed':d['seed'],'n_monte':d['n_monte']}
    out['verdict']=VERDICT(out,d)
    print(json.dumps(out,ensure_ascii=False,indent=2)); return out
if __name__=='__main__':
    main()
