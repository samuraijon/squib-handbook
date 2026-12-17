import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Polygon, Rectangle, Ellipse
BG="#121212"; NAVY="#202b45"; EDGE="#5a6d93"; RED="#c8102e"; DRK="#7a0c1e"; GREY="#9aa3b2"
fig=plt.figure(figsize=(19.2,10.8),dpi=100); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1920); ax.set_ylim(1080,0); ax.axis("off"); fig.patch.set_facecolor(BG)
ax.add_patch(Rectangle((90,55),120,10,color=RED))
ax.text(90,110,"One costume on screen = four in real life",color="white",fontsize=50,fontweight="bold",va="center")
ax.text(92,180,"Three are modified and rigged, one stays new",color=GREY,fontsize=24,va="center")
hits=[(dx,dy) for dy in (480,600) for dx in (-70,0,70)]
def burst(cx,cy):
    for k in range(9):
        a=k*2*np.pi/9+0.2
        for r0 in (6,13,20):
            ax.plot([cx+r0*np.cos(a),cx+(r0+5)*np.cos(a)],[cy+r0*np.sin(a),cy+(r0+5)*np.sin(a)],color="#c9d2e3",lw=1.4)
def outline(cx,cy):
    ax.add_patch(Rectangle((cx-20,cy-16),40,90,fill=False,ec="#c9d2e3",lw=1.4,ls=(0,(4,3))))
def blown(cx,cy):
    ax.add_patch(Ellipse((cx,cy+40),26,80,color=DRK)); ax.add_patch(Ellipse((cx,cy),42,42,color=RED)); ax.add_patch(Ellipse((cx,cy),14,14,color="black"))
cards=[("HERO","Modified inside, not fired","Clean shots before the hit",RED,"prep"),
       ("TAKE 1","Prepared and fired","Blown on the first take",RED,"blown"),
       ("TAKE 2","Prepared, not yet fired","Ready for the next take",RED,"prep"),
       ("SPARE","New, not used","Kept untouched",  "white","new")]
for i,(t,s,s2,c,state) in enumerate(cards):
    x=280+i*450
    pts=[(x-115,755),(x-115,455),(x-195,515),(x-220,480),(x-130,387),(x-35,357),(x+35,357),(x+130,387),(x+220,480),(x+195,515),(x+115,455),(x+115,755)]
    ax.add_patch(Polygon(pts,closed=True,fc=NAVY,ec=EDGE,lw=3)); ax.plot([x,x],[357,755],color=EDGE,lw=2)
    for y in (490,560,628,698): ax.plot([x-115,x+115],[y,y],color="#34415f",lw=1)
    if state!="new": ax.plot([x-110,x+110],[440,440],color="#e8b04a",lw=2.2,ls=(0,(7,5)))
    for dx,dy in hits:
        if state=="prep": outline(x+dx,dy); burst(x+dx,dy)
        elif state=="blown": outline(x+dx,dy); blown(x+dx,dy)
    ax.text(x,812,t,color=c,fontsize=38,fontweight="bold",ha="center",va="center")
    ax.text(x,870,s,color="#d6dbe4",fontsize=22,ha="center",va="center")
    ax.text(x,920,s2,color=GREY,fontsize=18,ha="center",va="center")
ax.text(90,1010,"Yellow dashed line: cut to reach the inside.   Dashed outline: where each squib sits.   Rays: the perforated burst pattern.",color=GREY,fontsize=17)
fig.savefig("site/img/G02_four_jackets.png",facecolor=BG)
