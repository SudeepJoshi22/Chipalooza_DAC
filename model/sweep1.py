from arch import *
print("fine-section only (coarse ideal, offsets 0, Ron 0): DNL/INL in 12-bit LSB")
print(f"{'sigma_f':>8} {'unit area um2':>14} | {'arch':7} INL p99  DNL p99  mono%  INL<=4&DNL<=1 %  INL<=4&DNL<=0.5 %")
for s in [0.003,0.01,0.02,0.035]:
    for a in ['r2r','string']:
        r=run(a,n=200,sig_c=0,sig_f=s,sig_os=0,ron_frac=0)
        print(f"{s*100:7.1f}% {(A_R/s)**2:14.1f} | {a:7} {r['inl_p99']:7.2f} {r['dnl_p99']:7.2f} {r['mono']:6.1f} {r['y_all_dnl1']:10.1f} {r['y_dnl05']:14.1f}")
