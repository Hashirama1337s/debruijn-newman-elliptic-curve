\\ ECDBN probe: exact Hecke eigenvalues a_n (arithmetic normalisation) for 11.2.a.a and 1.12.a.a, n <= 20000,
\\ plus root numbers and the first zeros. PARI is a REFERENCE here; a_n are cross-checked against the eta-product
\\ expansion in Python (probe/eta_check.py) before any use.
default(nbthreads,1); print("nbthreads=", default(nbthreads));
default(realprecision, 38); default(parisizemax, 2000000000);
M = 20000;
E = ellinit([0,-1,1,-10,-20]);
print("11a conductor=", ellglobalred(E)[1], " rootno=", ellrootno(E), " j=", E.j);
v = ellan(E, M);
write1("coeffs_11a.txt", ""); \\ touch
s = Str(v[1]); for(n=2, M, s = concat(s, Str(",", v[n]))); write("coeffs_11a.txt", s);
D = mfDelta(); if(mfcoefs(D,3) != [0,1,-24,252], error("Delta check"));
w = mfcoefs(D, M);  \\ w[1] = a_0
s = Str(w[2]); for(n=2, M, s = concat(s, Str(",", w[n+1]))); write("coeffs_delta.txt", s);
print("Delta a_1..6 = ", vector(6,n,w[n+1]));
L1 = lfuncreate(E); L2 = lfuncreate(D);
print("11a lfunrootres: ", lfunrootres(L1)[3], "   Delta lfunrootres: ", lfunrootres(L2)[3]);
z1 = lfunzeros(L1, 40); z2 = lfunzeros(L2, 40);
print("11a zeros gamma (s = 1 + i gamma, arithmetic centre) up to 40: ", z1);
print("Delta zeros gamma up to 40: ", z2);
\\ normalisation check: Lambda_PARI(1+i g) real for root number +1 (both)
print("11a Lambda(1 + 3i) = ", lfunlambda(L1, 1 + 3*I));
print("Delta Lambda(6 + 3i) = ", lfunlambda(L2, 6 + 3*I));
