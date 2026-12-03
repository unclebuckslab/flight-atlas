import numpy as np,math
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=Image.open('/home/claude/dl/sr/SR_HR.tif');print(im.size,im.mode)
a=np.asarray(im.convert('L'));H,W=a.shape
h=np.bincount(a[::7,::7].ravel(),minlength=256);print('mode',h.argmax(),'pcts',np.percentile(a[::7,::7],[1,5,25,50,75,95,99]))
def merc(lon0,lon1,lat0,lat1,w,name,q=80):
    my=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2))
    y0,y1=my(lat1),my(lat0);hh=int(round(w*(y0-y1)/math.radians(lon1-lon0)))
    ys=y0+(y1-y0)*(np.arange(hh)+.5)/hh;lats=np.degrees(2*np.arctan(np.exp(ys))-math.pi/2)
    lons=lon0+(lon1-lon0)*(np.arange(w)+.5)/w
    r=np.clip(((90-lats)/180*H),0,H-1.001);c=np.clip(((lons+180)/360*W),0,W-1.001)
    r0=r.astype(int);c0=c.astype(int);fr=(r-r0)[:,None];fcn=(c-c0)[None,:]
    A=a.astype(np.float32)
    v=(A[r0][:,c0]*(1-fr)*(1-fcn)+A[r0+1][:,c0]*fr*(1-fcn)+A[r0][:,c0+1]*(1-fr)*fcn+A[r0+1][:,c0+1]*fr*fcn)
    return v,name,q
def save(v,name,q,flat):
    d=v-flat
    alpha=np.where(d<0,np.clip(-d/ (flat-40),0,1)*200,np.clip(d/(255-flat),0,1)*150)
    alpha=np.where(np.abs(d)<5,0,alpha)
    rgb=np.where(d<0,0,255).astype(np.uint8)
    out=np.dstack([rgb,rgb,rgb,alpha.astype(np.uint8)])
    Image.fromarray(out,'RGBA').save('/home/claude/atlas2/'+name,quality=q,method=6);import os;print(name,out.shape,os.path.getsize('/home/claude/atlas2/'+name)//1024,'KB')
import sys
flat=float(sys.argv[1]) if len(sys.argv)>1 else None
if flat:

    save(*merc(-128,-64,22,54,2880,'relief-na.webp',42),flat)
