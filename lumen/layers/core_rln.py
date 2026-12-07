"""Six-state RLN core, copy-forward for the packaged intervention layer (C8, round 208).

This is `experiments/rln-identifiability/model.py` (rounds 40-61) with ONE addition: an effector hook
`p['u']`, a callable (t, y, p) -> (kill_b, kill_pl, block, clear) that lets an intervention module act on
the state. With `p['u']` unset or None every term is exactly the original, which
tests/test_intervention.py checks term-by-term against the file in experiments/ (atol 0).

The original stays the canonical copy for rounds 40-61; this one is what `lumen` imports. Do not edit the
equations here without re-running tests/test_intervention.py, which will fail if the two diverge.

Status of this core in LUMEN: slot `mechanistic` is FAILED (it loses to a 0-1 parameter rule out of sample,
rounds 50/53/61/78/82/83/85). It is used for structural questions - what an intervention can and cannot
reach - never for patient prediction. Research and simulation only.
"""

import numpy as np
from scipy.integrate import solve_ivp

Y0 = np.array([1., 1., 1., 1., 1., 0.])
STATES = ('B', 'Ps', 'Pl', 'Ab', 'A', 'D')
BASELINE = np.array([4.17, 78.2, 1.0, 1.0])     # UPCR, eGFR, autoAb, B-cell


def make_params(phi=0.0):
    """Reference parameterisation. Steady state is exact; eGFR never hits its clamp."""
    d_B, d_Ps, d_Pl, d_Ab, k_clear = 0.030, 0.10, 0.0019, 0.033, 0.10
    return dict(
        d_B=d_B, d_Ps=d_Ps, d_Pl=d_Pl, d_Ab=d_Ab, k_clear=k_clear,
        s_B=d_B, f_s=d_Ps, f_l=d_Pl,            # -> B* = Ps* = Pl* = 1
        g_s=0.4 * d_Ab, g_l=0.6 * d_Ab,         # -> Ab* = 1
        k_a=k_clear,                            # -> A*  = 1
        kill=0.25,
        k_dam=6.0e-5, k_tox=1.2e-5,             # the degenerate pair
        p0=4.17, G0=92.0, c_inf=0.15,           # UPCR* = 4.17, eGFR* = 78.2
        s_inf=0.30, tau_s=45.0,
        phi=phi,
        # CD19-directed depletion window. OFF by default: the core carries no therapy,
        # and interventions are supplied as modules. The round-40/41 identifiability
        # analysis switches it on, because that analysis IS a depletion study -- the
        # long-lived-pool decay rate d_Pl is only identifiable from the depletion nadir.
        dep_kill=0.0, dep_on=180.0, dep_off=240.0,
        # Route 3 (rounds 35/38): a REVERSIBLE drug-haemodynamic eGFR offset, distinct
        # from monotone damage. A calcineurin inhibitor lowers filtration pressure, which
        # lowers both protein leak and eGFR without destroying nephrons -- so at any
        # single timepoint it mimics nephron loss in both observables. Declared in
        # prereg_round48.md before fitting. Zero by default.
        h_drug=0.0, drug_on=0.0, drug_off=1e9,
        # Activity-INDEPENDENT progression (round 49). Round 48's holdout was falsified on
        # the placebo arm because dD/dt tracked activity A, so damage decelerated as
        # background immunosuppression took hold, while the real arm declined near
        # linearly for two further years. k_prog accrues damage even when activity is
        # controlled. Declared in prereg_round49.md before fitting. Zero by default.
        k_prog=0.0,
        # Round 50 repair. leak_red is a REAL reduction in glomerular protein leak while
        # the drug is on: it lowers both the observed UPCR and the proteinuria-driven
        # toxicity term in dD/dt. Round 49 section 4 found the previous implementation
        # applied the reduction post-hoc to the observation only, so the drug lowered
        # what was measured but not what damaged the kidney.
        leak_red=0.0,
        # Effector hook (C8, round 208). None = the original core, exactly.
        u=None,
    )


def supp(t, p):
    """Background immunosuppression (MMF/steroid-like): 1.0 -> s_inf."""
    return p['s_inf'] + (1.0 - p['s_inf']) * np.exp(-t / p['tau_s'])


def _leak(t, p):
    """Multiplier on glomerular protein leak while the drug is on (1.0 = no drug effect)."""
    if p.get('leak_red', 0.0) > 0.0 and p['drug_on'] <= t <= p['drug_off']:
        return 1.0 - p['leak_red']
    return 1.0


def _eff(t, y, p):
    """Effector inputs at time t. (0,0,1,0) = no intervention, and each is an exact identity below."""
    u = p.get('u')
    if u is None:
        return 0.0, 0.0, 1.0, 0.0
    return u(t, y, p)


# Declared damage forms for the G6 sensitivity study (Hypothetical; not fitted). Each maps activity A to the
# damage driver g(A) >= 0; 'dmg_scale' multiplies only the activity terms, so k_prog is untouched.
_DMG_G = {
    'threshold': lambda A, p: max(A - p['dmg_Ac'], 0.0),
    'convex': lambda A, p: A * A,
}


def rhs(t, y, p):
    B, Ps, Pl, Ab, A, D = y
    kill_b, kill_pl, block, clear = _eff(t, y, p)
    Dc = min(max(D, 0.0), 0.95)
    N = 1.0 - Dc                       # surviving nephron fraction
    s = supp(t, p)
    fb = 1.0 + p['phi'] * Dc           # damage -> antigen -> B-cell activation
    # CD19-directed depletion reaches B and Ps only. Pl is CD19-negative.
    k = p['dep_kill'] if p['dep_on'] <= t <= p['dep_off'] else 0.0
    # Damage form (G6, round 217). Off (no 'dmg_form' key, or 'linear') keeps the original expression exactly.
    form = p.get('dmg_form')
    if form is None or form == 'linear':
        dD = (p['k_dam'] * A + p['k_tox'] * p['p0'] * A * N * _leak(t, p)
              + p['k_prog']) * N  # monotone
    else:
        gA = _DMG_G[form](A, p)
        dD = (p.get('dmg_scale', 1.0) * (p['k_dam'] * gA + p['k_tox'] * p['p0'] * gA * N * _leak(t, p))
              + p['k_prog']) * N
    return [
        p['s_B'] * s * fb * block - p['d_B'] * B - k * B - kill_b * B,
        p['f_s'] * s * B - p['d_Ps'] * Ps - k * Ps - kill_b * Ps,
        p['f_l'] * s * B - p['d_Pl'] * Pl - kill_pl * Pl,
        p['g_s'] * Ps + p['g_l'] * Pl - (p['d_Ab'] + clear) * Ab,
        p['k_a'] * Ab - p['k_clear'] * A,
        dD,
    ]


def observe(y, p, t=None):
    """UPCR, eGFR, autoantibody, B-cell. UPCR is attenuated by nephron loss (the fold).

    When t is given and h_drug > 0, applies the reversible route-3 haemodynamic offset
    to eGFR while the drug is on.
    """
    B, Ps, Pl, Ab, A, D = y
    N = 1.0 - np.clip(D, 0.0, 0.95)
    haemo = 1.0
    if t is not None and p.get('h_drug', 0.0) > 0.0 and p['drug_on'] <= t <= p['drug_off']:
        haemo = 1.0 - p['h_drug']
    leak = _leak(t, p) if t is not None else 1.0
    return np.array([
        p['p0'] * A * N * leak,
        p['G0'] * N * max(1.0 - p['c_inf'] * A, 0.05) * haemo,
        Ab,
        B,
    ])


def simulate(p, tgrid, rtol=1e-11, atol=1e-13, y0=None):
    """Tight tolerances by default (needed for finite-difference sensitivity).

    For population runs use rtol=1e-7: verified to change UPCR_52 by 2e-9 relative
    against the tight solve. Round 43 v1 inherited 1e-11 here and died at its own
    300 s timeout, which is the same failure round 36 recorded.
    """
    sol = solve_ivp(rhs, (0.0, tgrid[-1]), Y0 if y0 is None else y0, args=(p,),
                    t_eval=tgrid, method='LSODA', rtol=rtol, atol=atol)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y.T


def obs_matrix(p, tgrid, **kw):
    Y = simulate(p, tgrid, **kw)
    return np.array([observe(y, p, t) for t, y in zip(tgrid, Y)])


def obs_vector(p, tgrid, channels, **kw):
    """Baseline-standardised, channel-major flattening (used by the sensitivity code)."""
    O = obs_matrix(p, tgrid, **kw) / BASELINE
    return O[:, channels].T.ravel()


def sens(p, pname, tgrid, channels, rel_h=1e-2, **kw):
    """Central finite difference on a relative step.

    rel_h=1e-2 is converged here: |cos| between the k_dam and k_tox sensitivity
    vectors is stable to the 9th decimal across rel_h 1e-1 .. 1e-5. Smaller steps
    amplify solver roundoff -- the apparent molecular sensitivity at phi=0 scales as
    exactly 1/h, which is the signature of a true zero.
    """
    h = abs(p[pname]) * rel_h
    pp = dict(p); pp[pname] += h
    pm = dict(p); pm[pname] -= h
    return (obs_vector(pp, tgrid, channels, **kw)
            - obs_vector(pm, tgrid, channels, **kw)) / (2 * h)


def treated(p, cni_supp=0.45, haemo=0.25):
    """Stylised voclosporin-like arm: extra immunosuppression plus a reversible
    haemodynamic UPCR drop (route 3, which rounds 35/38 found the data demands).

    NOT fitted to AURORA. Its effect size (+9.8 pp at CV 0.70) is weaker than
    voclosporin's observed (+18 pp), so absolute required-N figures derived from it
    must not be quoted about real trials.
    """
    q = dict(p)
    q['s_inf'] = p['s_inf'] * (1.0 - cni_supp)
    q['p0'] = p['p0'] * (1.0 - haemo)
    return q


# AURORA-like visit grid: 13 visits in year 1, 6-monthly to month 36,
# plus fortnightly sampling around a day 180-240 depletion window.
VISIT_GRID = np.unique(np.concatenate([
    np.arange(0, 365, 28.0),
    np.arange(365, 1096, 182.0),
    np.arange(170, 261, 14.0),
]))
