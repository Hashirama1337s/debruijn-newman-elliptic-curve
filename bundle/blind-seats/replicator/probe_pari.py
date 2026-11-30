import time, cypari2
pari = cypari2.Pari()
pari.allocatemem(2*10**9)
pari('default(nbthreads,1)'); print('nbthreads', pari('default(nbthreads)'))
pari.set_real_precision(60)
pari('E=ellinit([0,-1,1,-10,-20]); L=lfuncreate(E)')
for T in [5, 50, 1500, 3000, 4500]:
    for sig in [1, 5, -4]:
        t0=time.time()
        v = pari('lfunlambda(L, %s + %s*I)' % (sig, T))
        print(T, sig, time.time()-t0, str(v)[:60])
