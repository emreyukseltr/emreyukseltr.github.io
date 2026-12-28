import json,sys
f='/home/user/emreyukseltr.github.io/araclar/fabrika/s/steakhouse.sahne.json';J=json.load(open(f))
for a in sys.argv[1:]:
    k,r,o,v=a.split(':');next(x for x in J[k]['s'] if x['r']==r+'.webp')[o]=json.loads(v)
json.dump(J,open(f,'w'),ensure_ascii=False)
