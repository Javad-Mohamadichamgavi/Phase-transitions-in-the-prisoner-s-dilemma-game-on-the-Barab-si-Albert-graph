from dynamic7 import dynamic
import networkx as nx
import multiprocessing as mp
import numpy as np
def funcc(mmmm):
	gamalist=[0.45,0.46,0.47,0.48,0.49,0.50,0.51,0.52,0.53,0.54,0.55,0.56,0.57,0.58,0.59,0.60,0.61,0.62,0.63,0.64,0.65,0.66,0.67,0.68,0.69,0.70,0.71,.72,0.73,0.74,0.75]
	steplist=[1000000,2000000,2000000,5000000,5000000,10000000,10000000,12000000,12000000,15000000,15000000,20000000,20000000]
	nlist=[200,500,700,1000,2000,5000,10000,20000,30000,40000,50000,100000,200000]
	m=2
	T=1.1
	ooo2=np.zeros([2,len(gamalist)])
	mu=15
	beta=100
	mu2=3
	mu3=3
	eps=0.001
	N=nlist[mmmm]
	for pv in range(len(gamalist)):
		gama=gamalist[pv]
		print(gama,N)
		step=steplist[mmmm]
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
		ooo2[1,pv]=np.average(time_evoa[-(20*N):-1])/(mu2*mu3)
		tt=f"sim,N={N}.txt"
		np.savetxt(tt,ooo2)
def main():
	pool=mp.Pool(mp.cpu_count())
	results=pool.map(funcc,[0,1,2,3,4,5,6,7,8,9,10,11,12])
main()

