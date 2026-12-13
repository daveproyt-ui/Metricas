import sys
from decimal import Decimal, ROUND_HALF_UP
from data import *

# La consola de Windows usa cp1252 por defecto y falla con caracteres como "−" o "→".
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def _round(x, d):
    """Redondeo comercial (0,5 hacia arriba), no el redondeo bancario de Python."""
    q = Decimal(1).scaleb(-d)
    return Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP)

def st_low(x,g,r): return "Verde" if x<=g else ("Amarillo" if x<=r else "Rojo")
def st_high(x,g,r): return "Verde" if x>=g else ("Amarillo" if x>=r else "Rojo")
def f2(x): return f"{_round(x,2):.2f}".replace(".",",")
def f1(x): return f"{_round(x,1):.1f}".replace(".",",")
def pct(x,d=1): return f"{_round(x*100,d):.{d}f}".replace(".",",")+" %"
def md(head,rows):
    s="| "+" | ".join(head)+" |\n|"+"|".join(["---"]*len(head))+"|\n"
    for r in rows: s+="| "+" | ".join(str(c) for c in r)+" |\n"
    return s

def t_producto():
    rows=[]
    for it,m,loc,ev,cu,d,c,cc in PROD:
        den=d/(loc/1000); cob=cu/ev; mn=.80 if CRIT[m]=="Alta" else .75
        pc="No aplica" if d==0 else pct(c/d)
        estado=f"Dens. {st_low(den,3,5)} · CC {st_low(cc,15,25)} · Cob. {'Cumple' if cob>=mn else 'No cumple'} · Crít. {'Cumple' if c==0 else 'No cumple'}"
        rows.append([it,m,f2(den),pct(cob),pc,cc,estado])
    return md(["Iteración","Módulo","Densidad (def/KLOC)","Cobertura","% críticos","CC máx.","Estado por indicador"],rows)

def t_globales():
    rows=[]
    for it in range(1,5):
        rs=[r for r in PROD if r[0]==it]
        L=sum(r[2] for r in rs);E=sum(r[3] for r in rs);C=sum(r[4] for r in rs);D=sum(r[5] for r in rs);K=sum(r[6] for r in rs)
        simple=sum(r[4]/r[3] for r in rs)/5
        rows.append([it,f"{L:,}".replace(",","."),D,K,pct(C/E,2),f2(D/(L/1000)),st_low(D/(L/1000),3,5),pct(simple,1)])
    return md(["Iteración","Tamaño (LOC)","Defectos abiertos","Críticos abiertos","Cobertura global ponderada","Densidad global ponderada","Estado densidad","Promedio simple de coberturas (no válido, solo comparación)"],rows)

def t_proceso():
    rows=[]
    for it,n,ce,di,re,rv,pr,ac,ap,pt,ig in PROC:
        tmr=di/ce; rr=re/ce; rp=rv/pr; pl=ac/ap
        rows.append([it,f"{f2(tmr)} ({st_low(tmr,3,5)})",f"{pct(rr)} ({st_low(rr,.1,.2)})",f"{pct(rp)} ({st_high(rp,.9,.75)})",
                     f"{pct(pl)} ({st_high(pl,.9,.75)})",pt,f1(pt/ig),f"{n+re-ce:+d}"])
    return md(["Iteración","Tiempo medio de resolución (días)","Tasa de reapertura","Cobertura de revisión de PR","Cumplimiento del plan de calidad","Productividad (puntos aceptados)","Puntos por integrante (5)","Variación neta del inventario"],rows)

def t_consistencia():
    rows=[]; inv=INV0
    for it,n,ce,di,re,*_ in PROC:
        fin=inv+n+re-ce
        s=sum(r[5] for r in PROD if r[0]==it)
        rows.append([it,inv,n,re,ce,fin,s,fin-s,"Consistente" if fin==s else "Discrepancia"])
        inv=fin
    return md(["Iteración","Inventario inicial","+ Nuevos","+ Reabiertos","− Cerrados","Inventario final reconstruido","Σ defectos abiertos (5 módulos)","Diferencia","Resultado"],rows)

def t_proyecto():
    rows=[]
    for it,pp,pa,ep,er,cp,cr in PROY:
        br=(pa-pp)/ALC*100; dc=(cr-cp)/cp
        rows.append([it,pct(pa/ALC,0),pct(pp/ALC,0),f"{br:+.0f} ({st_high(br,0,-5)})",f"{er-ep:+d}",pct((er-ep)/ep),
                     f"{cr-cp:+,}".replace(",","."),f"{pct(dc)} ({st_low(dc,0,.10)})",pct(cr/PRES),ALC-pa])
    return md(["Iteración","Avance real","Avance planificado","Brecha (p.p.)","Desv. esfuerzo (h-p)","Desv. relativa esfuerzo","Desv. costo (USD)","Desv. relativa costo","Presupuesto consumido","Puntos pendientes"],rows)

def t_cc():
    rows=[]
    for m in [x[0] for x in MODS]:
        v=[[r for r in PROD if r[0]==it and r[1]==m][0][7] for it in range(1,5)]
        rows.append([m,*v,f"{v[3]-v[0]:+d}",st_low(v[3],15,25)])
    return md(["Módulo","It. 1","It. 2","It. 3","It. 4","Variación","Estado it. 4"],rows)

if __name__=="__main__":
    for f in (t_producto,t_globales,t_proceso,t_consistencia,t_proyecto,t_cc): print(f())
