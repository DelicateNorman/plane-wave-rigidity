"""Finite stages only, in area coordinates. No numerical construction claim."""
from fractions import Fraction as F

import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

mpl.rcParams.update({"font.family":"DejaVu Sans","pdf.fonttype":42})
ink,teal,fog,terra="#142F4B","#00635E","#DBF1EB","#A14224"
fig=plt.figure(figsize=(10.8,3.2))
fig.text(.035,.905,"How a void can have area but no interior",fontsize=16,
         color=ink,weight="bold")
fig.text(.035,.807,"One cell in area coordinates   /   Green: material     Blue: removed teeth and crossbar     Rust: outward ray",
         fontsize=10,color=teal)
tau=F(1,32)
goal=F(3,8)/(1-tau)
for col,n in enumerate((1,2,5)):
    ax=fig.add_axes([.035+.321*col,.23,.285,.43])
    ax.set_xlim(0,1)
    ax.set_ylim(-.02,1.24)
    ax.set_axis_off()
    ax.add_patch(Rectangle((0,0),1,1,fc=fog,ec="none"))
    bands=[(tau,1-tau)]
    for i in range(1,n+1):
        L=(goal+(1-2*tau-goal)/2**i)/2**i
        bands=[c for a,b in bands for c in ((a,a+L),(b-L,b))]
    for a,b in bands:
        ax.add_patch(Rectangle((float(a),float(tau)),float(b-a),float(1-tau),fc=ink,ec="none"))
    ax.plot([float(tau),float(1-tau)],[1,1],lw=2,c=ink,solid_capstyle="butt")
    ax.annotate("",(.5,1.29),(.5,1),annotation_clip=False,
                arrowprops={"arrowstyle":"->","lw":1.65,"color":terra})
    w=(1-tau)*sum(b-a for a,b in bands)
    ax.text(0,-.21,"Step "+str(n)+"     /     "+str(2**n)+" teeth     /     "+f"{float(100*w):.2f}% void",
            fontsize=10,weight="bold",color=ink)
fig.text(.035,.031,"Limit: the gaps are dense, the void fraction tends to 37.5%, and each tooth still meets the crossbar.",
         fontsize=10,color=teal)
fig.savefig("comb.png",dpi=175)
fig.savefig("comb.pdf",metadata={"CreationDate":None,"ModDate":None})
