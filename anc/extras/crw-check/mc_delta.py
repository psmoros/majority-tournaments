# crw-check: Monte Carlo estimate of delta(K) = E[max_j (j/K - X_(j))] (= E sup_r (Fhat(r)-r), Fhat(r)=#{X_i<r}/K).
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from delta_exact import delta_A
rng = np.random.default_rng(20261201)
for K, N in [(2, 2_000_000), (3, 2_000_000), (4, 2_000_000), (6, 1_000_000), (36, 1_000_000), (37, 1_000_000), (121, 1_000_000), (122, 1_000_000)]:
    s = s2 = 0.0; done = 0; ch = 100_000
    jk = np.arange(1, K + 1) / K
    while done < N:
        X = np.sort(rng.random((ch, K)), axis=1)
        d = (jk - X).max(axis=1)
        s += d.sum(); s2 += (d * d).sum(); done += ch
    m = s / N; sd = (s2 / N - m * m) ** 0.5 / N ** 0.5
    ex = float(delta_A(K))
    print("K=%3d N=%d MC=%.6f +- %.6f (1 s.e.)  exact=%.6f  z=%.2f" % (K, N, m, sd, ex, (m - ex) / sd), flush=True)
