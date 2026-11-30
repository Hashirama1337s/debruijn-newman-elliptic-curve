\\ BAR-E3 PARI prediction v3, piece 13 (reference; shares no code with cert_core_ec). 11.2.a.a, t = 19/50.
\\ H_t(x) = (4 pi t)^(-1/2) int e^(-v^2/(4t)) H_0(x - i v) dv, H_0(z) = Lambda_PARI(1 + i z/2)/2; for real x the terms at +-v are
\\ complex conjugates (Lambda(s) = Lambda(2 - s), real coefficients), so H_t(x) = c [w(0) L0 + 2 sum_{v>0} w(v) Re L(v)].
\\ Symmetric window |v| <= 10 (w|Lambda| there ~ e^-35 of its peak), trapezoid step 1/2 (error ~ e^-60 of int|g|), x step 1/10.
default(nbthreads,1); print("nbthreads=", default(nbthreads)); default(realprecision, 40); default(parisizemax, 4000000000);
E = ellinit([0,-1,1,-10,-20]); L = lfuncreate(E); t = 19/50; V = 10; h = 1/2;
Hreal(x) = my(s = lfunlambda(L, 1 + I*x/2)/2); forstep(v = h, V, h, s += 2*exp(-v^2/(4*t)) * real(lfunlambda(L, 1 + v/2 + I*x/2))/2); real(s) * h / sqrt(4*Pi*t);
Hfull(x, y) = my(s = 0.); forstep(v = -V, V, h, s += exp(-v^2/(4*t)) * lfunlambda(L, 1 + I*(x + I*(y - v))/2)/2); s * h / sqrt(4*Pi*t);
f = fileopen("pred_e3v3_13.txt", "w");
forstep(k = 36, 38, 1, x = 4996 + k/10; val = Hreal(x); filewrite(f, Str(x, " ", val)); print(x, " ", val)); fileclose(f); print("DONE piece 13");
