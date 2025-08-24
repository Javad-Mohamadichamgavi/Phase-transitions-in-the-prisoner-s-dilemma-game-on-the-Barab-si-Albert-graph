from dynamic7 import dynamic
import networkx as nx
import multiprocessing as mp
import numpy as np
def funcc(mmmm):
    tlist=[1.05,1.05,1.05,1.05,1.1,1.1,1.1,1.1,1.15,1.15,1.15,1.15,1.2,1.2,1.2,1.2,1.3,1.3,1.3,1.3]
    xlis=[0,1,2,3,0,1,2,3,0,1,2,3,0,1,2,3,0,1,2,3,4]
    gamalist=[0.00,0.05,0.10,0.15,0.20,0.25,0.30,0.32,0.34,0.36,0.38,0.40,0.42,0.44,0.45,0.46,0.47,0.48,0.49,0.50,0.51,0.52,0.53,0.54,0.55,0.56,0.57,0.58,0.59,0.60,0.61,0.62,0.63,0.64,0.65,0.66,0.67,0.68,0.69,0.70,0.71,0.72,0.73,0.74,0.75,0.80,0.85,0.90,0.95,1.00]
    N=2000
    m=2
    T=tlist[mmmm]
    ooo2=np.zeros([2,len(gamalist)])
    mu=15
    beta=100
    step=10000000
    mu2=3
    mu3=3
    pv=0
    eps=0.001
    for gama in gamalist:
        print(mmmm,gama)
        a=1-gama
        b=0-gama
        c=T-gama
        d=0-gama
        x=0
        time_evoa=np.zeros([step])
        for ne in range(mu2):
            freq=np.zeros([mu])
            network=nx.barabasi_albert_graph(N,m)
            degree_lis=np.array(list(network.degree()))[:,1]
            degreebef=np.zeros([N])
            for i in range(1,N):
                degreebef[i]=degreebef[i-1]+degree_lis[i-1]
            EN=np.sum(degree_lis)
            neiboring_lis=np.zeros([EN])
            k=0
            for i in range(N):
                nel=list(network.neighbors(i))
                for j in nel:
                    neiboring_lis[k]=j
                    k+=1 
            for vb in range(mu3):
                time_evo=np.zeros([step])
                strategy_lis=np.random.randint(0,2,N)
                dynamic(a,b,c,d,eps,beta,freq,time_evo,strategy_lis,neiboring_lis+1,degree_lis,degreebef,N,EN,mu,step)
                x=x+np.average(freq)
                time_evoa=time_evoa+time_evo/mu
        ooo2[0,pv]=gama
        ooo2[1,pv]=np.average(time_evoa[-(30*N):-1])/(mu2*mu3)
        pv+=1
        tt=f'sim,T={T},gen={xlis[mmmm]}.txt'
        np.savetxt(tt,ooo2)
def main():
    pool=mp.Pool(mp.cpu_count())
    results=pool.map(funcc,[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19])
main()

