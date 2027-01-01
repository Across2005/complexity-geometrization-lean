# -*- coding: utf-8 -*-
import math
# MPS bipartite entropy bound S <= ln D
def S_mps_max(D): return math.log(D)
assert abs(S_mps_max(2)-math.log(2))<1e-12
# area law: S constant (bounded by ln D for constant D)
D_const=8; S_area=1.5
assert S_area<=S_mps_max(D_const)
# volume law S=c*N forces D>=exp(c*N): exponential
c=0.5
def D_needed(N): return math.exp(c*N)
for N in (10,20,40):
    S=c*N
    assert math.log(D_needed(N))>=S-1e-9
ratio=D_needed(20)/D_needed(10)
assert abs(ratio-math.exp(c*10))<1e-6 and ratio>1
print('S_MPS_max(D=2)=',round(S_mps_max(2),6),'(area law bounded)')
print('volume-law D_needed(10/20/40)=',round(D_needed(10),1),round(D_needed(20),1),round(D_needed(40),1))
print('growth ratio per +10 sites=',round(ratio,3),'(exponential)')
print('ALL CHECKS PASSED')
