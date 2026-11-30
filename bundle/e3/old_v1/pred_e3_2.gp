\ BAR-E3 PARI prediction (reference, shares no code with cert_core_ec): sign changes of H_{19/50}(x) on [4998, 5000]
\ H_t(x+iy) = (4 pi t)^(-1/2) int e^(-v^2/(4t)) H_0(x + i(y - v)) dv,  H_0(z) = Lambda_PARI(1 + i z/2)/2  (11.2.a.a)
\ symmetric window |v| <= 12, trapezoid step 1/4 (error ~ exp(-4 pi^2 t / h^2) = e^-240 relative to int|g|); x-grid step 1/20
default(nbthreads,1); print("nbthreads=", default(nbthreads)); default(realprecision, 40); default(parisizemax, 4000000000);
E = ellinit([0,-1,1,-10,-20]); L = lfuncreate(E); t = 19/50; V = 12; h = 1/4;
Li = lfuninit(L, [1, 13/2, 2502]);
H(x, y) = my(s = 0.); forstep(v = -V, V, h, s += exp(-v^2/(4*t)) * lfunlambda(Li, 1 + I*(x + I*(y - v))/2) / 2); s * h / sqrt(4*Pi*t);
f = fileopen("pred_e3_2.txt", "w");
prev = 0; nch = 0;
forstep(x = 4998, 5000, 1/20, val = real(H(x, 0)); filewrite(f, Str(x, " ", val)); if(prev != 0 && sign(val) != sign(prev), nch++; filewrite(f, Str("CHANGE ", x - 1/20, " ", x))); prev = val);
filewrite(f, Str("COUNT ", nch)); fileclose(f); print("COUNT ", nch);
if(2 == 2, print("CHECK H(5000 + i/2) = ", H(5000, 1/2)));
