import os,sys
SRC='/home/claude/dl/demotiles/font/';OUT='/home/claude/atlas2/glyphs/'
def varint(b,i):
    v=0;s=0
    while True:
        x=b[i];i+=1;v|=(x&127)<<s;s+=7
        if x<128:return v,i
def fields(b):
    i=0;out=[]
    while i<len(b):
        k,i=varint(b,i);f,w=k>>3,k&7
        if w==0:v,i=varint(b,i)
        elif w==2:l,i=varint(b,i);v=b[i:i+l];i+=l
        else:raise Exception('wire %d'%w)
        out.append((f,w,v))
    return out
for src,dst in(('Noto Sans Regular','regular'),('Noto Sans Bold','bold'),('Noto Sans Italic','italic')):
    os.makedirs(OUT+dst,exist_ok=True)
    for rg in('0-255','256-511','512-767','8192-8447'):
        b=open(SRC+src+'/'+rg+'.pbf','rb').read()
        top=fields(b);assert all(f==1 and w==2 for f,w,_ in top)
        for _,_,st in top:
            fs=fields(st);name=[v for f,w,v in fs if f==1][0].decode();r=[v for f,w,v in fs if f==2][0].decode()
            gl=[fields(v) for f,w,v in fs if f==3];ids=[[v for f,w,v in g if f==1][0] for g in gl]
            other=[f for f,w,v in fs if f not in(1,2,3)]
            assert not other and all(all(f in(1,2,3,4,5,6,7) for f,w,v in g) for g in gl)
            print(dst,rg,name,r,len(ids),min(ids) if ids else '',max(ids) if ids else '',len(b)//1024,'KB')
        open(OUT+dst+'/'+rg+'.pbf','wb').write(b)
