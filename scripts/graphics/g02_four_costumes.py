import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Polygon, Rectangle, Ellipse
BG="#121212"; NAVY="#202b45"; EDGE="#5a6d93"; RED="#c8102e"; DRK="#7a0c1e"; GREY="#9aa3b2"; YEL="#e8b04a"; LT="#c9d2e3"
HITS=[(dx,dy) for dy in (470,590) for dx in (-55,55)]   # top of each squib outline
H=80
def draw(fname,title,sub,cards):
    fig=plt.figure(figsize=(19.2,10.8),dpi=100); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1920); ax.set_ylim(1080,0); ax.axis("off"); fig.patch.set_facecolor(BG)
    ax.add_patch(Rectangle((90,55),120,10,color=RED))
    ax.text(90,110,title,color="white",fontsize=46,fontweight="bold",va="center")
    ax.text(92,180,sub,color=GREY,fontsize=24,va="center")
    for i,(t,s,s2,c,parts) in enumerate(cards):
        x=280+i*450
        pts=[(x-115,755),(x-115,455),(x-195,515),(x-220,480),(x-130,387),(x-35,357),(x+35,357),(x+130,387),(x+220,480),(x+195,515),(x+115,455),(x+115,755)]
        ax.add_patch(Polygon(pts,closed=True,fc=NAVY,ec=EDGE,lw=3)); ax.plot([x,x],[357,755],color=EDGE,lw=2)
        if "cut" in parts:
            for dx in (-55,55):
                mx=x+dx+(32 if dx<0 else -32)
                ax.plot([mx,mx],[HITS[0][1]-5,HITS[-1][1]+H+5],color=YEL,lw=3,ls=(0,(6,4)))
        for dx,dy in HITS:
            cx=x+dx; hy=dy+H-12   # hole at bottom of the outline
            if "outline" in parts:
                ax.add_patch(Rectangle((cx-20,dy),40,H,fill=False,ec=LT,lw=1.4,ls=(0,(4,3))))
            if "burst" in parts:
                for k in range(9):
                    a=k*2*np.pi/9+0.2
                    for r0 in (6,13,20):
                        ax.plot([cx+r0*np.cos(a),cx+(r0+5)*np.cos(a)],[hy+r0*np.sin(a),hy+(r0+5)*np.sin(a)],color=LT,lw=1.4)
            if "blown" in parts:
                ax.add_patch(Ellipse((cx,hy+26),22,52,color=DRK)); ax.add_patch(Ellipse((cx,hy),40,40,color=RED)); ax.add_patch(Ellipse((cx,hy),13,13,color="black"))
        ax.text(x,812,t,color=c,fontsize=36,fontweight="bold",ha="center",va="center")
        ax.text(x,870,s,color="#d6dbe4",fontsize=22,ha="center",va="center")
        ax.text(x,920,s2,color=GREY,fontsize=18,ha="center",va="center")
    ax.text(90,1010,"Yellow dashed line: lining cut open for access.   Dashed outline: where each squib sits.   Rays: burst pattern, at the bottom of the squib.",color=GREY,fontsize=16)
    fig.savefig("site/img/"+fname,facecolor=BG); plt.close(fig)
R=("cut","outline")
draw("G02b_four_jackets.png","Option B: the hero is the third take","Hero opened inside; the spare stays new and can be returned",[
 ("HERO","Lining opened, shell intact","Acting now, third take if needed",RED,("cut",)),
 ("TAKE 1","Rigged and fired","Blown on the first take",RED,R+("blown",)),
 ("TAKE 2","Rigged, not yet fired","Ready for the second take",RED,R+("burst",)),
 ("SPARE","New, not used","Can be returned","white",())])
draw("G02_four_jackets.png","Option A: the spare is the third take","Hero stays untouched; the spare is opened and weakened, no hits",[
 ("HERO","Untouched","Acting before the hit","white",()),
 ("TAKE 1","Rigged and fired","Blown on the first take",RED,R+("blown",)),
 ("TAKE 2","Rigged, not yet fired","Ready for the second take",RED,R+("burst",)),
 ("SPARE / TAKE 3","Opened and weakened, no hits","Hits installed only if needed",RED,("cut","burst"))])
