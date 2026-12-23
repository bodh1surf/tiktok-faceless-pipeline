import json,sys,os
vid=sys.argv[1]; d=json.load(open(f'../v2/{vid}/script.json')); out=f'/tmp/dm/{vid}'; os.makedirs(out,exist_ok=True)
t=0.0; words=[]; timing=[]
for l in d['lines']:
    ws=l['text'].split(); st=t; wl=[]
    for w in ws: wl.append({'w':w,'s':round(t,3),'e':round(t+.33,3)}); t+=.36
    words.append(wl); timing.append({'start':st,'end':t,'next':t+.25}); t+=.25
json.dump(d,open(f'{out}/script.json','w')); json.dump(words,open(f'{out}/words.json','w')); json.dump(timing,open(f'{out}/timing.json','w'))
