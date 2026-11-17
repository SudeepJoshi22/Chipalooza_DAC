import numpy as np
rng=np.random.default_rng(3); V=3.3
def seg(osA,osB,leap,sig=0.01):
    rc=1+sig*rng.standard_normal(64); tc=np.concatenate([[0],np.cumsum(rc)])/rc.sum()*V   # 65 coarse taps
    rf=1+sig*rng.standard_normal(64); tf=np.concatenate([[0],np.cumsum(rf)])/rf.sum()     # 65 fine taps, 0=A end
    out=np.zeros(4096)
    for code in range(4096):
        k,j=code>>6,code&63
        if leap:
            if k%2==0: A,B,t=tc[k]+osA,tc[k+1]+osB,j          # A on even tap (bottom)
            else:      A,B,t=tc[k+1]+osA,tc[k]+osB,64-j       # A on even tap (top), fine index inverted
        else:          A,B,t=tc[k]+osA,tc[k+1]+osB,j          # A always bottom
        out[code]=A+tf[t]*(B-A)
    lsb=(out[-1]-out[0])/4095; d=np.diff(out)/lsb-1
    inl=(out-out[0]-lsb*np.arange(4096))/lsb
    return np.abs(inl).max(), d.min(), d.max(), np.all(np.diff(out)>0)
for dos in [0.001,0.005,0.020]:
    for leap in [False,True]:
        r=np.array([seg(+dos/2,-dos/2,leap) for _ in range(20)])
        print(f"offset difference {dos*1e3:4.0f} mV  {'leapfrog' if leap else 'fixed   '}  INL max {r[:,0].max():5.2f} LSB  DNL min {r[:,1].min():6.2f}  DNL max {r[:,2].max():5.2f}  monotonic {r[:,3].mean()*100:.0f}%")
print("--- other offset sign, coarse/fine mismatch 0.1% ---")
for dos in [0.001,0.005,0.020]:
    for leap in [False,True]:
        r=np.array([seg(-dos/2,+dos/2,leap,sig=0.001) for _ in range(20)])
        print(f"offset difference {dos*1e3:4.0f} mV  {'leapfrog' if leap else 'fixed   '}  INL max {r[:,0].max():5.2f} LSB  DNL min {r[:,1].min():6.2f}  DNL max {r[:,2].max():5.2f}  monotonic {r[:,3].mean()*100:.0f}%")
print("--- coarse string alone: unit mismatch vs INL (leapfrog, offsets 0) ---")
for s in [0.01,0.003,0.001]:
    r=np.array([seg(0,0,True,sig=s) for _ in range(40)])
    print(f"mismatch {s*100:.1f}%  INL p99 {np.percentile(r[:,0],99):.2f} LSB")
