from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from data import *

# Escribe en la carpeta img/ de la raíz del proyecto, que es la que usa el informe.
OUT = Path(__file__).resolve().parents[2] / "img"
OUT.mkdir(parents=True, exist_ok=True)
C=["#257de0","#f47230","#00b894","#f2a600","#ee7fac","#008a17"]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,"axes.spines.right":False,
 "axes.edgecolor":"#999","axes.grid":True,"grid.color":"#e6e6e6","grid.linewidth":.8,"axes.axisbelow":True,"text.color":"#191919","axes.titleweight":"bold","axes.titlesize":11})
mods=[m[0] for m in MODS]; its=[1,2,3,4]
get=lambda it,m:[r for r in PROD if r[0]==it and r[1]==m][0]
def pct1(x):
    """Un decimal con redondeo comercial (6,25 -> 6,3, no 6,2)."""
    v=Decimal(str(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{v:+.1f}"
def save(f,n): f.tight_layout(); f.savefig(OUT / f"{n}.png", dpi=160); plt.close(f)
# 1 defects & density it4
f,ax=plt.subplots(1,2,figsize=(10,3.6))
d=[get(4,m)[5] for m in mods]; den=[get(4,m)[5]/(get(4,m)[2]/1000) for m in mods]
b=ax[0].bar(mods,d,color=C[0],width=.6); ax[0].bar_label(b,padding=2); ax[0].set_title("Defectos abiertos por módulo (it. 4)"); ax[0].set_ylabel("Defectos")
cols=["#c0392b" if x>5 else ("#f2a600" if x>3 else "#008a17") for x in den]
b=ax[1].bar(mods,den,color=cols,width=.6); ax[1].bar_label(b,labels=[f"{x:.2f}" for x in den],padding=2)
ax[1].axhline(3,ls="--",c="#666",lw=1); ax[1].axhline(5,ls="--",c="#666",lw=1)
ax[1].text(4.45,3.05,"verde ≤3",fontsize=8,color="#666",ha="right"); ax[1].text(4.45,5.05,"rojo >5",fontsize=8,color="#666",ha="right")
ax[1].set_title("Densidad de defectos abiertos (def/KLOC, it. 4)"); ax[1].set_ylabel("def/KLOC"); ax[1].set_ylim(0,7.2)
save(f,"g1_defectos_densidad")
# 2 coverage
f,ax=plt.subplots(figsize=(8,4))
for i,m in enumerate(mods):
    v=[get(it,m)[4]/get(it,m)[3]*100 for it in its]
    ax.plot(its,v,marker="o",lw=2,color=C[i],label=f"{m} ({CRIT[m].lower()})"); ax.annotate(f"{v[-1]:.0f}%",(4,v[-1]),xytext=(6,0),textcoords="offset points",va="center",fontsize=8)
g=[sum(get(it,m)[4] for m in mods)/sum(get(it,m)[3] for m in mods)*100 for it in its]
ax.plot(its,g,ls="--",lw=2,color="#191919",label="Global ponderada")
ax.axhline(80,c="#c0392b",lw=1,ls=":"); ax.text(1,80.6,"mínimo alta 80%",fontsize=8,color="#c0392b")
ax.axhline(75,c="#d28e05",lw=1,ls=":"); ax.text(1,73.3,"mínimo media 75%",fontsize=8,color="#d28e05")
ax.set_xticks(its); ax.set_xlabel("Iteración"); ax.set_ylabel("Cobertura de líneas (%)"); ax.set_title("Evolución de la cobertura de líneas por módulo")
ax.legend(fontsize=8,ncol=3,loc="lower right"); save(f,"g2_cobertura")
# 3 TMR
f,ax=plt.subplots(figsize=(6,3.4)); t=[p[3]/p[2] for p in PROC]
ax.plot(its,t,marker="o",lw=2,color=C[0])
for x,y in zip(its,t): ax.annotate(f"{y:.2f}",(x,y),xytext=(0,7),textcoords="offset points",ha="center",fontsize=9)
ax.axhspan(0,3,color="#c6efce",alpha=.5); ax.axhspan(3,5,color="#ffeb9c",alpha=.5); ax.axhspan(5,7,color="#ffc7ce",alpha=.5)
ax.set_ylim(0,7); ax.set_xticks(its); ax.set_xlabel("Iteración"); ax.set_ylabel("Días"); ax.set_title("Tiempo medio de resolución")
save(f,"g3_tmr")
# 4 reopen & PR
f,ax=plt.subplots(1,2,figsize=(10,3.4))
r=[p[4]/p[2]*100 for p in PROC]; pr=[p[5]/p[6]*100 for p in PROC]
for a,v,tt,zones in ((ax[0],r,"Tasa de reapertura (%)",[(0,10,"#c6efce"),(10,20,"#ffeb9c"),(20,35,"#ffc7ce")]),(ax[1],pr,"Cobertura de revisión de PR (%)",[(90,100,"#c6efce"),(75,90,"#ffeb9c"),(50,75,"#ffc7ce")])):
    for lo,hi,c in zones: a.axhspan(lo,hi,color=c,alpha=.5)
    a.plot(its,v,marker="o",lw=2,color=C[1] if a is ax[0] else C[0])
    for x,y in zip(its,v): a.annotate(f"{y:.1f}%",(x,y),xytext=(0,7),textcoords="offset points",ha="center",fontsize=9)
    a.set_xticks(its); a.set_xlabel("Iteración"); a.set_title(tt)
ax[0].set_ylim(0,35); ax[1].set_ylim(50,100); save(f,"g4_reapertura_pr")
# 5 avance
f,ax=plt.subplots(figsize=(6,3.4))
ax.plot(its,[p[1] for p in PROY],marker="o",lw=2,ls="--",color="#666",label="Planificado")
ax.plot(its,[p[2] for p in PROY],marker="o",lw=2,color=C[0],label="Real")
for p in PROY: ax.annotate(f"{p[2]-p[1]:+d} p.p.",(p[0],p[2]),xytext=(0,-14),textcoords="offset points",ha="center",fontsize=8,color="#c0392b")
ax.set_xticks(its); ax.set_xlabel("Iteración"); ax.set_ylabel("% del alcance base"); ax.set_title("Avance real vs. planificado"); ax.legend(fontsize=8); save(f,"g5_avance")
# 6 costo
f,ax=plt.subplots(figsize=(6,3.4))
ax.plot(its,[p[5] for p in PROY],marker="o",lw=2,ls="--",color="#666",label="Planificado")
ax.plot(its,[p[6] for p in PROY],marker="o",lw=2,color=C[1],label="Real")
ax.axhline(12000,c="#c0392b",lw=1,ls=":"); ax.text(1,11600,"Presupuesto total USD 12.000",fontsize=8,color="#c0392b")
for p in PROY: ax.annotate(f"{pct1((p[6]-p[5])/p[5]*100)}%",(p[0],p[6]),xytext=(0,8),textcoords="offset points",ha="center",fontsize=8)
ax.set_xticks(its); ax.set_xlabel("Iteración"); ax.set_ylabel("USD acumulado"); ax.set_title("Costo real vs. planificado"); ax.legend(fontsize=8,loc="lower right"); save(f,"g6_costo")
# 7 CC
f,ax=plt.subplots(figsize=(6,3.4))
ax.axhspan(0,15,color="#c6efce",alpha=.5); ax.axhspan(15,25,color="#ffeb9c",alpha=.5); ax.axhspan(25,32,color="#ffc7ce",alpha=.5)
for i,m in enumerate(mods):
    v=[get(it,m)[7] for it in its]; ax.plot(its,v,marker="o",lw=2,color=C[i],label=m)
    ax.annotate(m,(4,v[-1]),xytext=(6,0),textcoords="offset points",va="center",fontsize=8)
ax.set_ylim(8,32); ax.set_xticks(its); ax.set_xlabel("Iteración"); ax.set_ylabel("CC máx."); ax.set_title("Complejidad ciclomática máxima por módulo"); ax.legend(fontsize=8,ncol=5,loc="upper left"); save(f,"g7_cc")
print("ok")
