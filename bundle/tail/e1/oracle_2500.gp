\\ BAR-E1 P4 PARI oracle (reference): |L_an(sigma + i T)| for 11.2.a.a, L_an(s) = L_E(s + 1/2), T = 2500
default(nbthreads,1); print("nbthreads=", default(nbthreads)); default(realprecision, 30); default(parisizemax, 4000000000);
E = ellinit([0,-1,1,-10,-20]); L = lfuncreate(E);
f = fileopen("oracle_2500.txt", "w");
foreach([-1/5, 0, 313/1000, 1/2, 4/5, 1, 6/5], s, if(2500 == 6000 && s == 6/5, next); v = abs(lfun(L, s + 1/2 + I*2500)); filewrite(f, Str(s, " ", 2500, " ", v)); print(s, " ", v));
fileclose(f); print("DONE oracle 2500");
