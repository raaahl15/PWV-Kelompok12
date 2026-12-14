import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Ellipse, Polygon
import numpy as np
BAND={0:'black',1:'#7b3f00',2:'red',3:'orange',4:'gold',5:'green',6:'blue',7:'purple',8:'grey',9:'white'}
def res(ax,x,y,val,vert=False,L=1.6,lab=None):
    d=[int(c) for c in val[:2]]; m=int(val[2])
    if vert:
        ax.plot([x,x],[y,y+L],color='#999',lw=1.5,zorder=3)
        ax.add_patch(FancyBboxPatch((x-0.13,y+L*0.25),0.26,L*0.5,boxstyle='round,pad=0.02',fc='#e8d3a7',ec='#8a7550',zorder=4))
        for i,c in enumerate(d+[m]): ax.add_patch(Rectangle((x-0.13,y+L*0.32+i*0.12),0.26,0.06,fc=BAND[c],zorder=5))
        ax.add_patch(Rectangle((x-0.13,y+L*0.66),0.26,0.06,fc='gold',zorder=5))
    else:
        ax.plot([x,x+L],[y,y],color='#999',lw=1.5,zorder=3)
        ax.add_patch(FancyBboxPatch((x+L*0.25,y-0.13),L*0.5,0.26,boxstyle='round,pad=0.02',fc='#e8d3a7',ec='#8a7550',zorder=4))
        for i,c in enumerate(d+[m]): ax.add_patch(Rectangle((x+L*0.32+i*0.12,y-0.13),0.06,0.26,fc=BAND[c],zorder=5))
        ax.add_patch(Rectangle((x+L*0.66,y-0.13),0.06,0.26,fc='gold',zorder=5))
def cer(ax,x,y): ax.plot([x-0.2,x+0.2],[y,y],color='#999',lw=1.2,zorder=3); ax.add_patch(Ellipse((x,y+0.18),0.42,0.3,fc='#e6a23c',ec='#a86b12',zorder=4))
def elco(ax,x,y): ax.add_patch(Circle((x,y),0.3,fc='#1f4e9c',ec='#0e2a57',lw=1.2,zorder=4)); ax.add_patch(Polygon([[x+0.12,y-0.28],[x+0.28,y-0.1],[x+0.28,y+0.1],[x+0.12,y+0.28]],fc='#cfd8ea',zorder=5))
def diode(ax,x,y,vert=True):
    ax.plot([x,x],[y,y+1.2],color='#999',lw=1.2,zorder=3); ax.add_patch(Rectangle((x-0.09,y+0.35),0.18,0.5,fc='#d9534f',alpha=0.55,ec='#8b2d2a',zorder=4)); ax.add_patch(Rectangle((x-0.09,y+0.75),0.18,0.07,fc='black',zorder=5))
def wire(ax,pts,c): ax.plot(*zip(*pts),color=c,lw=2.4,solid_capstyle='round',zorder=6)
def chip(ax,x,y,lab):
    ax.add_patch(Rectangle((x,y),2.4,1.0,fc='#222',ec='#000',zorder=4))
    ax.add_patch(Circle((x+0.12,y+0.5),0.1,fc='#444',zorder=5))
    for i in range(4):
        ax.add_patch(Rectangle((x+0.3+i*0.55,y-0.15),0.16,0.15,fc='#bbb',zorder=4)); ax.add_patch(Rectangle((x+0.3+i*0.55,y+1.0),0.16,0.15,fc='#bbb',zorder=4))
    ax.text(x+1.25,y+0.5,lab,color='white',ha='center',va='center',fontsize=8,fontweight='bold',zorder=6)

fig=plt.figure(figsize=(16,10),dpi=150)
# ---------- Panel A: breadboard ----------
ax=fig.add_axes([0.02,0.36,0.96,0.6]); ax.set_xlim(-6,42); ax.set_ylim(-3.5,14.6); ax.axis('off'); ax.set_aspect('equal')
ax.add_patch(FancyBboxPatch((0,0),40,10,boxstyle='round,pad=0.2',fc='#f4f4f0',ec='#bbb',zorder=1))
for yy,c in [(9.5,'#d33'),(9.1,'#36c'),(0.9,'#d33'),(0.5,'#36c')]: ax.plot([0.5,39.5],[yy,yy],color=c,lw=1,zorder=2)
for xx in np.arange(1,39.6,0.5):
    for yy in list(np.arange(1.6,4.6,0.5))+list(np.arange(5.6,8.6,0.5)): ax.add_patch(Circle((xx,yy),0.05,fc='#c9c9c2',zorder=2))
ax.add_patch(Rectangle((0.5,4.7),39,0.7,fc='#e5e5df',zorder=2))
ax.text(39.8,9.5,'+9 V',fontsize=7,color='#d33',va='center'); ax.text(39.8,9.1,'GND',fontsize=7,color='#36c',va='center')
ax.text(39.8,0.9,'3V3',fontsize=7,color='#d33',va='center'); ax.text(39.8,0.5,'GND',fontsize=7,color='#36c',va='center')
# ESP32
ax.add_patch(FancyBboxPatch((-5.6,2.0),4.6,6.0,boxstyle='round,pad=0.1',fc='#1b1b1b',ec='#000',zorder=4))
ax.add_patch(Rectangle((-4.9,5.4),3.2,2.2,fc='#9aa0a6',ec='#555',zorder=5)); ax.text(-3.3,6.5,'ESP32',ha='center',va='center',fontsize=9,fontweight='bold',zorder=6)
ax.add_patch(Rectangle((-3.8,1.6),1.0,0.5,fc='#bbb',ec='#666',zorder=5)); ax.text(-3.3,1.2,'USB → laptop',ha='center',fontsize=7)
for i,(t) in enumerate(['3V3','GND','GPIO34','GPIO35']): ax.text(-1.25,4.8-i*0.6,t,color='white',fontsize=6.5,ha='right',zorder=6)
wire(ax,[(-1.1,4.85),(0.3,4.85),(0.3,0.9),(1,0.9)],'#e04040')
wire(ax,[(-1.1,4.25),(0.0,4.25),(0.0,0.5),(1,0.5)],'#111')
# batteries
for k,bx in enumerate([13,17.5]):
    ax.add_patch(FancyBboxPatch((bx,10.9),3.6,1.5,boxstyle='round,pad=0.05',fc='#2b2b2b',ec='#000',zorder=4)); ax.add_patch(Rectangle((bx,11.9),3.6,0.5,fc='#e8b400',zorder=5)); ax.text(bx+1.8,11.3,'9V',color='white',ha='center',fontweight='bold',zorder=6)
wire(ax,[(14,10.9),(14,9.5)],'#e04040'); wire(ax,[(16.4,10.9),(16.4,9.1)],'#111'); wire(ax,[(18.5,10.9),(18.5,9.1)],'#111')
wire(ax,[(20.3,10.9),(20.3,10.3),(38,10.3),(38,8.4)],'#2e7d32'); ax.text(30,10.5,'−9 V (baris khusus)',fontsize=7,color='#2e7d32',ha='center')
wire(ax,[(0.7,9.1),(0.7,0.5)],'#111')
# channels
for ch,x0,gp,col in [(1,4,'GPIO34','#ff9800'),(2,22,'GPIO35','#8e24aa')]:
    chip(ax,x0+2,4.55,f'TL082 #{ch}')
    # power pins
    wire(ax,[(x0+2.38,5.7),(x0+2.38,9.5)],'#e04040'); wire(ax,[(x0+4.03,4.4),(x0+4.03,3.9),(16+18*(ch-1)-0.2,3.9),(16+18*(ch-1)-0.2,8.4),(38,8.4)],'#2e7d32')
    cer(ax,x0+1.2,8.3); cer(ax,x0+5.4,2.0)
    # stage1
    res(ax,x0+2.5,7.2,'104',L=1.6); cer(ax,x0+3.3,6.4)
    # stage2
    elco(ax,x0+6.0,7.6); res(ax,x0+5.8,2.6,'104',vert=False,L=1.6); res(ax,x0+3.2,2.8,'102',vert=True,L=1.4); cer(ax,x0+7.2,6.3)
    res(ax,x0+7.6,7.4,'104',L=1.6)
    # stage3
    elco(ax,x0+10.2,6.9); res(ax,x0+10.6,5.6,'104',vert=True,L=3.0); res(ax,x0+11.2,1.4,'104',vert=True,L=3.0)
    res(ax,x0+11.5,6.4,'102',L=1.6); diode(ax,x0+13.4,6.9); diode(ax,x0+13.4,2.0)
    wire(ax,[(x0+13.4,6.4),(x0+13.4,-1.2 - (ch-1)*0.5),(-1.1,-1.2-(ch-1)*0.5),(-1.1,3.65-(ch-1)*0.6)],col)
    # LED driver
    res(ax,x0+0.6,7.9,'391',vert=True,L=1.5)
    ax.text(x0+7,10.0 if ch==2 else 10.0,'',fontsize=1)
    ax.text(x0+7.5,-0.9-(ch-1)*0.5,f'CH{ch} → {gp}',fontsize=7.5,color=col,ha='center',va='bottom',fontweight='bold')
    # sensor cable
    wire(ax,[(x0+0.8,8.6),(x0+0.8,12.6+(ch-1)*0.0)],'#555')
    ax.text(x0+0.8,12.8,f'ke sensor CH{ch}\n({"jari tangan" if ch==1 else "jari kaki"})',fontsize=7.5,ha='center',va='bottom')
ax.text(20,12.7+0.9,'',fontsize=1)
ax.set_title('(a) Ilustrasi tampak atas breadboard: PPG 2 kanal + ESP32 (bukan foto, posisi lubang tidak presisi)',fontsize=11,loc='left')

# ---------- Panel B: setup ----------
bx=fig.add_axes([0.02,0.02,0.96,0.32]); bx.set_xlim(0,48); bx.set_ylim(0,16); bx.axis('off'); bx.set_aspect('equal')
# person lying/seated simplified (supine)
bx.add_patch(Rectangle((1,2.5),22,1.2,fc='#d7ccc8',ec='#8d6e63'))  # bed
bx.add_patch(Circle((3,5.3),1.3,fc='#f1c9a5',ec='#a1785a'))
bx.add_patch(FancyBboxPatch((4.4,4.0),9,2.4,boxstyle='round,pad=0.3',fc='#64b5f6',ec='#1e88e5'))
bx.add_patch(FancyBboxPatch((13.6,4.1),8,1.8,boxstyle='round,pad=0.3',fc='#455a64',ec='#263238'))
bx.add_patch(Polygon([[21.9,4.1],[22.9,4.0],[23.1,6.4],[22.3,6.6]],fc='#f1c9a5',ec='#a1785a'))
bx.plot([6,10.5],[6.4,8.6],color='#f1c9a5',lw=7,solid_capstyle='round'); bx.add_patch(Circle((10.8,8.8),0.5,fc='#f1c9a5',ec='#a1785a'))
for (x,y,l) in [(10.8,9.2,'CH1'),(22.9,6.9,'CH2')]:
    bx.add_patch(Rectangle((x-0.6,y-0.1),1.2,0.6,fc='#111')); bx.text(x,y+0.8,f'klip {l}',ha='center',fontsize=8,fontweight='bold')
bx.text(10.8,11.0,'jari tangan',ha='center',fontsize=8); bx.text(22.9,8.7,'jari kaki',ha='center',fontsize=8)
bx.annotate('',xy=(22.9,1.8),xytext=(10.8,1.8),arrowprops=dict(arrowstyle='<->',color='#c62828'))
bx.text(16.8,0.6,'ΔL = (jantung→kaki) − (jantung→tangan), diukur pakai meteran',ha='center',fontsize=8,color='#c62828')
# box
bx.add_patch(FancyBboxPatch((27,4),6,4,boxstyle='round,pad=0.2',fc='#eeeeee',ec='#555')); bx.text(30,6,'breadboard\nTL082 ×2\nESP32',ha='center',va='center',fontsize=8)
bx.plot([11.3,11.3,30,30],[9.5,13.2,13.2,8.2],color='#ff9800',lw=2); bx.plot([23.5,25,27],[7.2,8,6.5],color='#8e24aa',lw=2)
bx.plot([33.2,36],[6,6],color='#555',lw=2); bx.text(34.6,6.4,'USB',fontsize=7,ha='center')
# laptop
bx.add_patch(Rectangle((36,4.6),11,7.4,fc='#263238',ec='#111')); bx.add_patch(Rectangle((36.4,5.0),10.2,6.6,fc='white'))
bx.add_patch(Polygon([[35,4.6],[48,4.6],[47.2,3.6],[35.8,3.6]],fc='#90a4ae',ec='#455a64'))
t=np.linspace(0,3,300)
def ppg(t,d): ph=(t-d)%1.0; return np.where(ph<0.15,ph/0.15,np.exp(-(ph-0.15)/0.3))+0.25*np.exp(-((ph-0.45)/0.05)**2)
bx.plot(36.8+t*2.6,9.6+0.9*ppg(t,0),color='#ff9800',lw=1.2); bx.plot(36.8+t*2.6,7.8+0.9*ppg(t,0.12),color='#8e24aa',lw=1.2)
bx.text(44.8,10.6,'PWV',fontsize=7,ha='center'); bx.text(44.8,9.5,'-- m/s',fontsize=9,ha='center',fontweight='bold')
bx.text(44.8,8.3,'Δt  ΔL  HR',fontsize=6,ha='center'); bx.text(41.5,5.4,'GUI Python (contoh tampilan)',fontsize=6.5,ha='center',color='#555')
bx.set_title('(b) Ilustrasi susunan pengukuran',fontsize=11,loc='left')
fig.savefig('/home/user/PWV-Kelompok12/report/figures/ilustrasi_alat_jadi.png',bbox_inches='tight',facecolor='white')
