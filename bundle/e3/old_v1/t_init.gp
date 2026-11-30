default(nbthreads,1); default(realprecision, 40); default(parisizemax, 4000000000);
E = ellinit([0,-1,1,-10,-20]); L = lfuncreate(E);
t0=getwalltime(); Li = iferr(lfuninit(L, [1, 13/2, [2496, 2502]]), e, print("ERR ", e); 0); print("init ms ", getwalltime()-t0);
if(Li, t0=getwalltime(); a = lfunlambda(Li, 7 + 2500*I); print("eval ms ", getwalltime()-t0); print("init  ", a); print("direct", lfunlambda(L, 7 + 2500*I)); print("init1 ", lfunlambda(Li, 1+2500*I)); print("init-5 ", lfunlambda(Li, -5+2500*I)); print("dir-5 ", lfunlambda(L, -5+2500*I)));
