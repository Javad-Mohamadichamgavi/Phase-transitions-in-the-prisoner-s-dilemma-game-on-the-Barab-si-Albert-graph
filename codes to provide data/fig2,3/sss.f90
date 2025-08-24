subroutine dynamic(a,b,c,d,eps,beta,freq,time_evo,strategy_lis,neiboring_lis,degree_lis,degreebef,n1,n2,N,EN,mu,step)
	implicit none
	integer, intent(in) :: mu,N,EN,step
	integer, intent(in) :: n1,n2
	integer:: node,neib,neib2
	real(8), intent(in) :: a,b,c,d,eps,beta
	real(8), intent(inout) , Dimension(mu) :: freq
	real(8), intent(inout) , Dimension(step) :: time_evo
	integer, intent(in), Dimension(N) :: strategy_lis,degree_lis,degreebef
	integer, Dimension(N) :: stra
	integer, intent(in), Dimension(EN) :: neiboring_lis
	integer :: i,j,u,k
	real(8) :: r(5)
	real(8) :: fit_node,fit_neib,prob,ss
	Do i=1,mu
		stra=strategy_lis
		Do j=1,step
			call random_number(r)
			node=int(N*r(1)+1)
			neib2=int((degree_lis(node))*r(2)+1)
			neib=neiboring_lis(degreebef(node)+neib2)
			fit_node=0.
			fit_neib=0.
			Do u=degreebef(node)+1,degreebef(node)+degree_lis(node)
				k=neiboring_lis(u)
				fit_node=fit_node+stra(node)*(stra(k)*a+(1-stra(k))*b)+(1-stra(node))*(stra(k)*c+(1-stra(k))*d)
			end DO
			Do u=degreebef(neib)+1,degreebef(neib)+degree_lis(neib)
				k=neiboring_lis(u)
				fit_neib=fit_neib+stra(neib)*(stra(k)*a+(1-stra(k))*b)+(1-stra(neib))*(stra(k)*c+(1-stra(k))*d)
			end DO	
			prob=1./(1.+exp(beta*((fit_node)-(fit_neib))))
			if (r(3)<eps) then
				stra(node)=1-stra(neib)
			else
				if (r(5)<prob) then
					stra(node)=stra(neib)
				end if
			end if
			ss=sum(stra)
			time_evo(j)=time_evo(j)+ss/N
			if (MODULO(j, 100000)==0) then
				stra(n1)=1-stra(n1)
			end if
1010			continue
		end DO
		ss=sum(stra)
		freq(i)=ss/N	
	end Do
end subroutine dynamic
