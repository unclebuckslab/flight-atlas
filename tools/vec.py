import json,sys
NE='/home/claude/dl/ne/';OUT='/home/claude/atlas2/'
def load(n):return json.load(open(NE+n+'.geojson'))['features']
def rnd(c,d=3):
    if not c:return c
    if isinstance(c[0],(int,float)):return [round(c[0],d),round(c[1],d)]
    out=[rnd(x,d) for x in c]
    out=[x for x in out if x]
    if out and isinstance(out[0][0],(int,float)):
        o=[out[0]]
        for p in out[1:]:
            if p!=o[-1]:o.append(p)
        return o
    return out
def fc(fs):return {"type":"FeatureCollection","features":fs}
def dump(n,o):
    s=json.dumps(o,ensure_ascii=False,separators=(',',':'));open(OUT+n,'w').write(s);print(n,len(s)//1024,'KB')
# lakes
fs=[]
for f in load('ne_10m_lakes'):
    p=f['properties'];sr=p.get('scalerank',9)
    if sr<=4 and f['geometry']:fs.append({"type":"Feature","properties":{"r":sr,"n":p.get('name') or ""},"geometry":{"type":f['geometry']['type'],"coordinates":rnd(f['geometry']['coordinates'])}})
dump('lakes.json',fc(fs))
fs=[]
for f in load('ne_10m_rivers_lake_centerlines'):
    p=f['properties'];sr=p.get('scalerank',9)
    if sr<=6 and f["geometry"]:fs.append({"type":"Feature","properties":{"r":sr},"geometry":{"type":f["geometry"]["type"],"coordinates":rnd(f["geometry"]["coordinates"],2)}})
dump('rivers.json',fc(fs))
fs=[];import collections;cnt=collections.Counter()
for f in load('ne_10m_roads'):
    p=f['properties']
    if not f['geometry']:continue
    cnt[(p.get('type'),p.get('continent'))]+=1
    na=p.get('continent')=='North America'
    t=p.get('type');sr=p.get('scalerank',9)
    if (na and t in('Major Highway','Beltway','Secondary Highway') and sr<=6) or (not na and t=='Major Highway' and sr<=4):
        fs.append({"type":"Feature","properties":{"r":sr,"k":0 if t!="Secondary Highway" else 1},"geometry":{"type":f["geometry"]["type"],"coordinates":rnd(f["geometry"]["coordinates"],2)}})
dump('roads.json',fc(fs))
fs=[]
for f in load('ne_10m_admin_1_states_provinces_lines'):
    p=f['properties']
    if p.get('adm0_a3') in('CAN','MEX','IND','AUS','BRA') or p.get('ADM0_A3') in('CAN','MEX','IND','AUS','BRA'):
        fs.append({"type":"Feature","properties":{},"geometry":{"type":f['geometry']['type'],"coordinates":rnd(f['geometry']['coordinates'])}})
dump('admin1.json',fc(fs))
rows=[]
for f in load('ne_10m_populated_places_simple'):
    p=f['properties'];sr=p.get('scalerank',9);us=p.get('adm0_a3') in('USA','CAN','MEX')
    if sr<=6 or (us and sr<=8):
        rows.append([p['name'],round(p['longitude'],3),round(p['latitude'],3),sr,1 if p.get('adm0cap') else 0,int(p.get('pop_max') or 0)//1000])
rows.sort(key=lambda r:(r[3],-r[5]))
dump('cities.json',rows);print(len(rows),'cities')
