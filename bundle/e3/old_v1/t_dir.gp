default(nbthreads,1); default(realprecision, 40); default(parisizemax, 4000000000);
E = ellinit([0,-1,1,-10,-20]); L = lfuncreate(E);
t0=getwalltime(); a = lfunlambda(L, 7 + 2500*I); print("ms ", getwalltime()-t0, " ", a);
t0=getwalltime(); a = lfunlambda(L, 3 + 2500.3*I); print("ms ", getwalltime()-t0, " ", a);
t0=getwalltime(); a = lfunlambda(L, -2 + 2500.6*I); print("ms ", getwalltime()-t0, " ", a);
