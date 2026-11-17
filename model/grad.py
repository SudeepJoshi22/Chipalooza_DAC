import numpy as np
rng=np.random.default_rng(2); M=4096
def inl(v):
    lsb=(v[-1]-v[0])/(len(v)-1); return np.max(np.abs((v-v[0]-lsb*np.arange(len(v)))/lsb))
def string(sig,g,order):
    pos=order/(M-1)-0.5                    # physical position along the gradient, -0.5..0.5
    r=(1+g*pos)*(1+sig*rng.standard_normal(M))
    return np.concatenate([[0],np.cumsum(r)])[:-1]
straight=np.arange(M)
# folded: string runs up row 0, down row 1, ... in a 64x64 array; gradient along rows (y)
y=np.repeat(np.arange(64),64)
folded_y=y*(M-1)/63
# 'centroid-paired' : string order alternates rows from outside in (0,63,1,62,...)
rows=np.array([v for p in zip(range(32),range(63,31,-1)) for v in p])
cc=np.repeat(rows,64)*(M-1)/63
for g in [0.002,0.01]:
  for name,o in [("straight / folded along gradient",straight),("rows interleaved from both edges",cc)]:
    vals=[inl(string(0.01,g,o)) for _ in range(100)]
    print(f"gradient {g*100:.1f}% end-to-end, unit sigma 1%: {name:34s} INL p99.7 {np.percentile(vals,99.7):.2f} LSB")
