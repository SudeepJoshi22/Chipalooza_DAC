import numpy as np
rng=np.random.default_rng(1)
N=12; M=2**N
def inl_dnl(v):
    # endpoint-fit INL/DNL in LSB
    lsb=(v[-1]-v[0])/(len(v)-1)
    ideal=v[0]+lsb*np.arange(len(v))
    return np.max(np.abs((v-ideal)/lsb)), np.max(np.abs(np.diff(v)/lsb-1)), np.all(np.diff(v)>0)
def string_dac(sig):
    r=1+sig*rng.standard_normal(M)        # 4096 unit resistors
    taps=np.concatenate([[0],np.cumsum(r)])[:-1]/np.sum(r)
    return taps
def r2r_dac(sig):
    # voltage-mode R-2R: bit k switches its 2R leg to Vref or 0; solve by superposition via Thevenin
    R=1+sig*rng.standard_normal(N)       # series R between nodes (unit)
    R2=2+sig*np.sqrt(2)*rng.standard_normal(N+1)  # 2R legs made of 2 units; leg N = termination
    # build output for every code via nodal analysis (linear: output = sum b_k * w_k)
    w=np.zeros(N)
    for k in range(N):
        # nodes 0..N-1 from LSB end; node0 has termination R2[N] to ground and leg 0; series R between node i and i+1; output at node N-1
        n=N; G=np.zeros((n,n)); I=np.zeros(n)
        for i in range(n):
            G[i,i]+=1/R2[i]
            if i==k: I[i]+=1/R2[i]
        G[0,0]+=1/R2[N]
        for i in range(n-1):
            g=1/R[i]; G[i,i]+=g; G[i+1,i+1]+=g; G[i,i+1]-=g; G[i+1,i]-=g
        w[k]=np.linalg.solve(G,I)[n-1]
    codes=np.arange(M)
    bits=(codes[:,None]>>np.arange(N))&1
    return bits@w
for sig in [0.001,0.003,0.01]:
    for name,f in [("string",string_dac),("R-2R",r2r_dac)]:
        res=np.array([inl_dnl(f(sig)) for _ in range(200)])
        inl=res[:,0]; dnl=res[:,1]; mono=res[:,2]
        print(f"sigma_unit={sig*100:.1f}%  {name:6s}  INL mean {inl.mean():.2f} p99 {np.percentile(inl,99.7):.2f} LSB | DNL mean {dnl.mean():.2f} p99.7 {np.percentile(dnl,99.7):.2f} LSB | monotonic {mono.mean()*100:.0f}%")
