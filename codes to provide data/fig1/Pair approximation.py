from scipy.special import comb,factorial
import networkx as nx
import numpy as np
import multiprocessing as mp
from scipy.integrate import solve_ivp
def system(t, y,k_2, k, T,γ ,llist,lnlist,pllist,comblist):
    ρ_c, ρ_cc = y
    β=10
    qcc=ρ_cc/ρ_c
    qdd=(1-2*ρ_c+ρ_cc)/(1-ρ_c)
    π_c2=k_2*(qcc-γ)/k-qcc
    π_d2=k_2*(T*(1-qdd)-γ)/k+T*qdd
    P_DC1=np.sum(pllist*(1-ρ_c)*((llist-lnlist)/llist)*comblist*(qdd**lnlist)*((1-qdd)**(llist-lnlist))*(1/(1+np.exp(β*((T*(llist-lnlist)-llist*γ)-π_c2)))))
    P_CD1=np.sum(pllist*ρ_c*((llist-lnlist)/llist)*comblist*(qcc**lnlist)*((1-qcc)**(llist-lnlist))*(1/(1+np.exp(β*((lnlist-llist*γ)-π_d2)))))
    P_DC2=np.sum(pllist*(1-ρ_c)*((llist-lnlist)/llist)*comblist*(qdd**lnlist)*((1-qdd)**(llist-lnlist))*(llist-lnlist)*(1/(1+np.exp(β*((T*(llist-lnlist)-llist*γ)-π_c2)))))
    P_CD2=np.sum(pllist*ρ_c*((llist-lnlist)/llist)*comblist*(qcc**lnlist)*((1-qcc)**(llist-lnlist))*lnlist*(1/(1+np.exp(β*((lnlist-llist*γ)-π_d2)))))
    drho_c_dt=((1)/2)*(P_DC1-P_CD1)
    drho_cc_dt=((1)/(k))*(P_DC2-P_CD2)
    return [drho_c_dt, drho_cc_dt]
def funcc(mmmm):
    tlist=[1.05,1.1,1.15,1.2,1.3]
    gamalist=[0.00,0.05,0.10,0.15,0.20,0.25,0.30,0.32,0.34,0.36,0.38,0.40,0.42,0.44,0.45,0.46,0.47,0.48,0.49,0.50,0.51,0.52,0.53,0.54,0.55,0.56,0.57,0.58,0.59,0.60,0.61,0.62,0.63,0.64,0.65,0.66,0.67,0.68,0.69,0.70,0.71,0.72,0.73,0.74,0.75,0.80,0.85,0.90,0.95,1.00]
    m=2
    T=tlist[mmmm]
    degree=np.zeros([100*10000])
    for i in range(100):
        network=nx.barabasi_albert_graph(10000,m)
        degree[i*10000:(i+1)*10000]=np.array(list(network.degree()))[:,1]
    k=np.average(degree)
    k_2=np.average(degree**2)
    plis=np.zeros([int(np.max(degree)+1-m)])
    for j in range(m,int(np.max(degree+1))):
        plis[j-m]=np.count_nonzero(degree == j)
    llist=[]
    lnlist=[]
    pllist=[]
    for l in range(m,201):
        for ln in range(l+1):
            pllist.append(plis[l-m]/np.sum(plis))
            llist.append(l)
            lnlist.append(ln)
    llist=np.array(llist)
    lnlist=np.array(lnlist)
    pllist=np.array(pllist)
    comblist=comb(llist,lnlist)
    ooo2=np.zeros([2,len(gamalist)])
    pv=0
    for γ in gamalist:
        print(T,γ)
        rho_c0 = 0.5 
        rho_cc0 = 0.25  
        y0 = [rho_c0, rho_cc0]
        t_span = (0, 2000)
        t_eval = np.linspace(*t_span, 2000)
        sol = solve_ivp(system, t_span, y0, t_eval=t_eval, args=(k_2, k, T,γ,llist,lnlist,pllist,comblist))
        ooo2[0,pv]=γ
        ooo2[1,pv]=sol.y[0,-1]
        pv+=1
        tt=f'ana,T={T}.txt'
        np.savetxt(tt,ooo2)
def main():
    pool=mp.Pool(mp.cpu_count())
    results=pool.map(funcc,[0,1,2,3,4])
main()
