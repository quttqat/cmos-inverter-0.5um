"""Iterative optimizer for tox and channel doping, 0.5 um CMOS (first-order MOS model, 300 K).
Assumptions: n+ poly NMOS, p+ poly PMOS, fixed oxide charge 5e10 cm^-2, long-channel Vth."""
import numpy as np

q, kT, ni = 1.602e-19, 0.02585, 1.0e10
eox, esi = 3.9*8.854e-14, 11.7*8.854e-14
Qf = q*5e10

def vth(tox_nm, N, pmos=False):
    cox  = eox/(tox_nm*1e-7)
    phiF = kT*np.log(N/ni)
    qdep = np.sqrt(4*q*esi*N*phiF)
    mag  = -(0.56+phiF) + 2*phiF + qdep/cox      # ideal |Vth|
    return -(mag + Qf/cox) if pmos else mag - Qf/cox

def cost(x, tox_rng):
    tox, lnn, lnp = x
    Nn, Np = 10**lnn, 10**lnp
    e_n = (vth(tox, Nn) - 0.70)/0.05
    e_p = (vth(tox, Np, True) + 0.80)/0.05
    # small penalty for leaving the project targets (tie-breaker)
    drift = ((tox-9.0)/0.9)**2 + (np.log10(Nn/8e16))**2 + (np.log10(Np/8e16))**2
    return e_n**2 + e_p**2 + 0.05*drift

def optimize(tox_rng, label, iters=20000, seed=1):
    rng = np.random.default_rng(seed)
    lo = np.array([tox_rng[0], np.log10(5e16), np.log10(5e16)])
    hi = np.array([tox_rng[1], np.log10(1.7e17), np.log10(1.7e17)])
    best = rng.uniform(lo, hi); best_c = cost(best, tox_rng)
    print(f"\n=== {label} ===")
    for i in range(1, iters+1):
        step = (hi-lo)*max(0.002, 0.3*(1-i/iters))
        trial = rng.uniform(lo, hi) if i % 10 == 0 else np.clip(best+rng.normal(0, step), lo, hi)
        c = cost(trial, tox_rng)
        if c < best_c: best, best_c = trial, c
        if i in (1,10,100,500,1000,5000,10000,20000):
            t, Nn, Np = best[0], 10**best[1], 10**best[2]
            print(f"iter {i:6d} cost {best_c:9.3f} tox {t:5.2f} Nn {Nn:.3e} Np {Np:.3e} "
                  f"Vtn {vth(t,Nn):.3f} Vtp {vth(t,Np,True):.3f}")
    return best

optimize((8.1, 9.9),  "A: tox held at 9 nm +/-10%")
optimize((9.0, 12.0), "B: tox free in published 3.3 V range")

optimize((13.5, 14.1), "C: published 5 V oxide range")

print("\nDoping needed for targets at 9 nm (ignoring the published limit):")
N = np.logspace(16, 18.3, 200000)
for name, p, goal in (("NMOS", False, 0.70), ("PMOS", True, -0.80)):
    i = np.argmin(abs(vth(9.0, N, p)-goal))
    print(f"  {name}: Nch = {N[i]:.2e} cm^-3")
