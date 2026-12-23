#!/usr/bin/env python3
"""
Offline 3D chaotic 3-body N-body integrator (BH1 + BH2 + Neutron Star/Pulsar)
and periodic 12-harmonic Fourier series fitter for Ghostty's deepfield-singularity.glsl.

Hard invariants verified on the FINAL Fourier-reconstructed trajectories:
  - M1 = 0.62, M2 = 0.38, M3 = 0.14
  - Exact COM conservation: M1*p1 + M2*p2 + M3*p3 == 0
  - Zero collisions:
      min(|p1 - p2|) >= 2.60
      min(|p1 - p3|) >= 2.00
      min(|p2 - p3|) >= 1.70
  - Bounded orbital extent: max(|p1|, |p2|, |p3|) <= 4.40
  - Rich chaotic dynamics: >= 2 close slingshot flybys + >= 1 clear eclipse where NS
    passes directly behind BH1 or BH2 from the shader camera (inc = 0.30 rad, camDist = 11.2).
"""

import json
import math
import os
import random
import sys

M1 = 0.62
M2 = 0.38
M3 = 0.14
MASSES = (M1, M2, M3)

# Physical/geometric parameters matching deepfield-singularity.glsl
G = 5.5                 # Gravitational constant in orbital units
C_PN = 14.0             # Effective speed of light for realistic ~5-10% 1PN perihelion precession
CAM_DIST = 11.2
CAM_INC = 0.30          # BINARY_INCLINATION
RS1 = 0.62
RS2 = 0.38
N_HARMONICS = 12
TARGET_PERIOD_SEC = 75.0
DEFAULT_ORBIT_SPEED = 0.14

MIN_D12 = 2.60
MIN_D13 = 2.00
MIN_D23 = 1.70
MAX_R = 4.40


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def vmul(a, s):
    return (a[0] * s, a[1] * s, a[2] * s)


def vdot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def vcross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def vnorm(a):
    return math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])


def accel(state):
    """3-body Newtonian + 1PN-like Schwarzschild precession acceleration."""
    p1, p2, p3, v1, v2, v3 = state
    pos = (p1, p2, p3)
    vel = (v1, v2, v3)
    acc = [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
    inv_c2 = 1.0 / (C_PN * C_PN)

    for i in range(3):
        for j in range(i + 1, 3):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            dz = pos[j][2] - pos[i][2]
            r2 = dx * dx + dy * dy + dz * dz
            r = math.sqrt(r2)
            inv_r3 = 1.0 / (r2 * r + 1e-12)

            # Relative angular momentum squared for 1PN-like perihelion advance:
            # a_PN ~ 3 G M L^2 / (c^2 r^5) * r_vec (preserves COM momentum!)
            rvx = vel[j][0] - vel[i][0]
            rvy = vel[j][1] - vel[i][1]
            rvz = vel[j][2] - vel[i][2]
            lx = dy * rvz - dz * rvy
            ly = dz * rvx - dx * rvz
            lz = dx * rvy - dy * rvx
            L2 = lx * lx + ly * ly + lz * lz
            pn_factor = 1.0 + 3.0 * L2 * inv_c2 / (r2 + 0.15)

            f = G * inv_r3 * pn_factor
            fi = f * MASSES[j]
            fj = f * MASSES[i]

            acc[i][0] += fi * dx
            acc[i][1] += fi * dy
            acc[i][2] += fi * dz
            acc[j][0] -= fj * dx
            acc[j][1] -= fj * dy
            acc[j][2] -= fj * dz

    return (
        v1, v2, v3,
        (acc[0][0], acc[0][1], acc[0][2]),
        (acc[1][0], acc[1][1], acc[1][2]),
        (acc[2][0], acc[2][1], acc[2][2]),
    )


def rk4_step(state, dt):
    k1 = accel(state)
    s2 = tuple(vadd(state[i], vmul(k1[i], 0.5 * dt)) for i in range(6))
    k2 = accel(s2)
    s3 = tuple(vadd(state[i], vmul(k2[i], 0.5 * dt)) for i in range(6))
    k3 = accel(s3)
    s4 = tuple(vadd(state[i], vmul(k3[i], dt)) for i in range(6))
    k4 = accel(s4)
    out = []
    for i in range(6):
        out.append((
            state[i][0] + (dt / 6.0) * (k1[i][0] + 2.0 * k2[i][0] + 2.0 * k3[i][0] + k4[i][0]),
            state[i][1] + (dt / 6.0) * (k1[i][1] + 2.0 * k2[i][1] + 2.0 * k3[i][1] + k4[i][1]),
            state[i][2] + (dt / 6.0) * (k1[i][2] + 2.0 * k2[i][2] + 2.0 * k3[i][2] + k4[i][2]),
        ))
    return tuple(out)


def zero_com(p1, p2, p3, v1, v2, v3):
    mt = M1 + M2 + M3
    cm = tuple((M1 * p1[k] + M2 * p2[k] + M3 * p3[k]) / mt for k in range(3))
    vm = tuple((M1 * v1[k] + M2 * v2[k] + M3 * v3[k]) / mt for k in range(3))
    return (vsub(p1, cm), vsub(p2, cm), vsub(p3, cm), vsub(v1, vm), vsub(v2, vm), vsub(v3, vm))


def make_initial_state(rng):
    """
    Generate tightly coupled 3D chaotic trinary initial conditions spanning
    polar, tilted retrograde, and resonant chaotic 3-body families where
    BH1-BH2 maintain sep >= 2.60 and NS weaves through dramatic 3D slingshots
    inside r <= 4.40 without colliding.
    """
    sep = rng.uniform(2.90, 3.38)
    ecc_bin = rng.uniform(0.0, 0.14)
    m_bin = M1 + M2
    r_bin = max(sep, 2.85)
    v_circ = math.sqrt(G * m_bin / r_bin)
    v_bin = v_circ * rng.uniform(1.00, 1.12) * math.sqrt(1.0 + ecc_bin)

    phi_b = rng.uniform(0.0, 2.0 * math.pi)
    inc_b = rng.uniform(-0.15, 0.15)
    cb, sb = math.cos(phi_b), math.sin(phi_b)
    ci, si = math.cos(inc_b), math.sin(inc_b)

    r_rel = (r_bin * cb, r_bin * sb * si, r_bin * sb * ci)
    v_rel = (-v_bin * sb, v_bin * cb * si, v_bin * cb * ci)

    p1 = vmul(r_rel, -M2 / m_bin)
    p2 = vmul(r_rel, M1 / m_bin)
    v1 = vmul(v_rel, -M2 / m_bin)
    v2 = vmul(v_rel, M1 / m_bin)

    # Neutron star: sample polar (45-100 deg) and inclined retrograde (115-165 deg) chaotic families
    r_ns = rng.uniform(3.45, 4.25)
    phi_ns = rng.uniform(0.0, 2.0 * math.pi)
    omega_node = rng.uniform(0.0, 2.0 * math.pi)
    inc_ns = rng.uniform(0.65, 2.85)  # 37 deg to 163 deg (polar + retrograde!)
    v_ns_scale = rng.uniform(0.86, 1.04) * math.sqrt(G * (m_bin + M3) / r_ns)

    # Position & velocity in NS orbital plane, then rotate by inc_ns around X and omega_node around Y
    cn, sn = math.cos(phi_ns), math.sin(phi_ns)
    x0, z0 = r_ns * cn, r_ns * sn
    vx0, vz0 = -v_ns_scale * sn, v_ns_scale * cn
    vr_kick = rng.uniform(-0.15, 0.15)
    vx0 += vr_kick * cn
    vz0 += vr_kick * sn

    cin, sin_n = math.cos(inc_ns), math.sin(inc_ns)
    # Tilt around X axis
    p3_t = (x0, z0 * sin_n, z0 * cin)
    v3_t = (vx0, vz0 * sin_n, vz0 * cin)
    # Rotate ascending node around Y axis
    cw, sw = math.cos(omega_node), math.sin(omega_node)
    p3 = rot_y(p3_t, cw, sw)
    v3 = rot_y(v3_t, cw, sw)

    return zero_com(p1, p2, p3, v1, v2, v3)


def rot_y(v, c, s):
    return (c * v[0] + s * v[2], v[1], -s * v[0] + c * v[2])


def rotate_fourier_y(f, angle):
    c, s = math.cos(angle), math.sin(angle)
    a0, ak, bk = f
    a0_r = list(rot_y(a0, c, s))
    ak_r = [list(rot_y(a, c, s)) for a in ak]
    bk_r = [list(rot_y(b, c, s)) for b in bk]
    return (a0_r, ak_r, bk_r)


def rotate_pts_y(pts, angle):
    c, s = math.cos(angle), math.sin(angle)
    return [rot_y(p, c, s) for p in pts]


def camera_eclipse_metrics(p_bh, p_ns, rs_bh):
    """
    Exact perspective ray impact parameter from shader camera
    C = (0, CAM_DIST*sin(CAM_INC), CAM_DIST*cos(CAM_INC)) looking at origin.
    Returns (is_behind, impact_param, depth_behind).
    """
    cam = (0.0, CAM_DIST * math.sin(CAM_INC), CAM_DIST * math.cos(CAM_INC))
    to_bh = vsub(p_bh, cam)
    to_ns = vsub(p_ns, cam)
    d_bh = vnorm(to_bh)
    d_ns = vnorm(to_ns)
    if d_ns <= d_bh + 0.35:
        return (False, 99.0, 0.0)
    # Ray from cam to NS; closest distance to BH
    u_ns = vmul(to_ns, 1.0 / d_ns)
    proj = vdot(to_bh, u_ns)
    if proj <= 0.0 or proj >= d_ns:
        return (False, 99.0, 0.0)
    closest = vsub(to_bh, vmul(u_ns, proj))
    b = vnorm(closest)
    return (True, b, d_ns - d_bh)


def fit_periodic_fourier(traj_p1, traj_p2, i0, i1, n_harm=N_HARMONICS):
    """
    Create a C2-continuous periodic loop from trajectory slice [i0, i1] using
    smooth cosine-overlap blending of the trailing margin into the leading margin
    (preserving >85% of the interior as exact untouched N-body points), then fit
    exact real Fourier coefficients up to n_harm harmonics.
    """
    L = i1 - i0
    # Overlap half-width M: blend [i1 - M .. i1 + M] seamlessly across boundary
    M = min(L // 10, i0, len(traj_p1) - 1 - i1)
    M = max(M, 0)

    def blend_and_fit(pts):
        closed = []
        for k in range(L):
            if M > 0 and k < M:
                # Smooth C2 quintic blend from tail (i1 + k) into head (i0 + k)
                u = (k + 0.5) / float(M)
                w = u * u * u * (10.0 + u * (-15.0 + 6.0 * u))  # 0 at k=0 -> 1 at k=M
                p_head = pts[i0 + k]
                p_tail = pts[i1 + k]
                closed.append((
                    p_tail[0] * (1.0 - w) + p_head[0] * w,
                    p_tail[1] * (1.0 - w) + p_head[1] * w,
                    p_tail[2] * (1.0 - w) + p_head[2] * w,
                ))
            else:
                closed.append(pts[i0 + k])

        a0 = [0.0, 0.0, 0.0]
        ak = [[0.0, 0.0, 0.0] for _ in range(n_harm)]
        bk = [[0.0, 0.0, 0.0] for _ in range(n_harm)]
        invL = 1.0 / L
        for k in range(L):
            phi = 2.0 * math.pi * k * invL
            p = closed[k]
            for c in range(3):
                a0[c] += p[c] * invL
            for h in range(1, n_harm + 1):
                ch = math.cos(h * phi)
                sh = math.sin(h * phi)
                for c in range(3):
                    ak[h - 1][c] += 2.0 * p[c] * ch * invL
                    bk[h - 1][c] += 2.0 * p[c] * sh * invL

        return (a0, ak, bk), closed

    f1, c1 = blend_and_fit(traj_p1)
    f2, c2 = blend_and_fit(traj_p2)
    return f1, f2, c1, c2


def eval_fourier(f, phi):
    a0, ak, bk = f
    x, y, z = a0[0], a0[1], a0[2]
    vx, vy, vz = 0.0, 0.0, 0.0
    for h in range(1, len(ak) + 1):
        ch = math.cos(h * phi)
        sh = math.sin(h * phi)
        a = ak[h - 1]
        b = bk[h - 1]
        x += a[0] * ch + b[0] * sh
        y += a[1] * ch + b[1] * sh
        z += a[2] * ch + b[2] * sh
        vx += h * (-a[0] * sh + b[0] * ch)
        vy += h * (-a[1] * sh + b[1] * ch)
        vz += h * (-a[2] * sh + b[2] * ch)
    return (x, y, z), (vx, vy, vz)


def verify_fourier_orbit(f1, f2, raw_p1, raw_p2, n_samples=2000):
    """Verify all geometric & dynamic invariants directly on the Fourier reconstruction."""
    min_d12 = 1e9
    min_d13 = 1e9
    min_d23 = 1e9
    max_d12 = 0.0
    max_d13 = 0.0
    max_d23 = 0.0
    max_r = 0.0
    max_com = 0.0
    max_v3 = 0.0
    min_v3 = 1e9

    best_ec1 = (99.0, 0.0, 0.0)  # (impact_param, phase, depth)
    best_ec2 = (99.0, 0.0, 0.0)
    ec1_frames = 0
    ec2_frames = 0

    d13_series = []
    d23_series = []
    v3_series = []

    for i in range(n_samples):
        phi = 2.0 * math.pi * i / n_samples
        p1, v1 = eval_fourier(f1, phi)
        p2, v2 = eval_fourier(f2, phi)
        p3 = tuple(-(M1 * p1[c] + M2 * p2[c]) / M3 for c in range(3))
        v3 = tuple(-(M1 * v1[c] + M2 * v2[c]) / M3 for c in range(3))

        com = vnorm(tuple(M1 * p1[c] + M2 * p2[c] + M3 * p3[c] for c in range(3)))
        if com > max_com:
            max_com = com

        d12 = vnorm(vsub(p1, p2))
        d13 = vnorm(vsub(p1, p3))
        d23 = vnorm(vsub(p2, p3))
        r1 = vnorm(p1)
        r2 = vnorm(p2)
        r3 = vnorm(p3)
        spd3 = vnorm(v3)

        min_d12 = min(min_d12, d12)
        min_d13 = min(min_d13, d13)
        min_d23 = min(min_d23, d23)
        max_d12 = max(max_d12, d12)
        max_d13 = max(max_d13, d13)
        max_d23 = max(max_d23, d23)
        max_r = max(max_r, r1, r2, r3)
        max_v3 = max(max_v3, spd3)
        min_v3 = min(min_v3, spd3)

        d13_series.append(d13)
        d23_series.append(d23)
        v3_series.append(spd3)

        beh1, b1, dep1 = camera_eclipse_metrics(p1, p3, RS1)
        if beh1 and b1 < best_ec1[0]:
            best_ec1 = (b1, phi, dep1)
        if beh1 and b1 < 1.15 * RS1:
            ec1_frames += 1

        beh2, b2, dep2 = camera_eclipse_metrics(p2, p3, RS2)
        if beh2 and b2 < best_ec2[0]:
            best_ec2 = (b2, phi, dep2)
        if beh2 and b2 < 1.35 * RS2:
            ec2_frames += 1

    # Count distinct close slingshot flybys (local minima of min(d13, d23) < 2.65)
    min_ns_d = [min(d13_series[i], d23_series[i]) for i in range(n_samples)]
    flybys = []
    for i in range(n_samples):
        im = (i - 1) % n_samples
        ip = (i + 1) % n_samples
        if min_ns_d[i] < min_ns_d[im] and min_ns_d[i] <= min_ns_d[ip] and min_ns_d[i] < 2.65:
            # Ensure well separated in phase from prior flyby
            if not flybys or (i - flybys[-1][0]) > n_samples // 16:
                body = "BH1" if d13_series[i] < d23_series[i] else "BH2"
                flybys.append((i, 2.0 * math.pi * i / n_samples, body, min_ns_d[i], v3_series[i]))

    # Compute Fourier RMS error against raw N-body segment
    N = len(raw_p1) - 1
    sq_err = 0.0
    for i in range(N):
        phi = 2.0 * math.pi * i / N
        p1, _ = eval_fourier(f1, phi)
        p2, _ = eval_fourier(f2, phi)
        p3 = tuple(-(M1 * p1[c] + M2 * p2[c]) / M3 for c in range(3))
        rp1 = raw_p1[i]
        rp2 = raw_p2[i]
        rp3 = tuple(-(M1 * rp1[c] + M2 * rp2[c]) / M3 for c in range(3))
        sq_err += (
            vdot(vsub(p1, rp1), vsub(p1, rp1))
            + vdot(vsub(p2, rp2), vsub(p2, rp2))
            + vdot(vsub(p3, rp3), vsub(p3, rp3))
        ) / 3.0
    rms_err = math.sqrt(sq_err / N)

    # Compute mean BH1-BH2 separation (reference for BINARY_SEPARATION scaling)
    mean_d12 = 0.0
    for i in range(n_samples):
        phi = 2.0 * math.pi * i / n_samples
        p1, _ = eval_fourier(f1, phi)
        p2, _ = eval_fourier(f2, phi)
        mean_d12 += vnorm(vsub(p1, p2)) / n_samples

    # Speed ratio (eccentricity / slingshot dynamic range)
    speed_ratio = max_v3 / max(min_v3, 1e-6)

    ok = (
        min_d12 >= MIN_D12
        and min_d13 >= MIN_D13
        and min_d23 >= MIN_D23
        and max_r <= MAX_R
        and len(flybys) >= 2
        and (best_ec1[0] < 0.72 or best_ec2[0] < 0.55)
    )

    return {
        "ok": ok,
        "min_d12": min_d12,
        "max_d12": max_d12,
        "mean_d12": mean_d12,
        "min_d13": min_d13,
        "max_d13": max_d13,
        "min_d23": min_d23,
        "max_d23": max_d23,
        "max_r": max_r,
        "max_com": max_com,
        "max_v3_dphi": max_v3,
        "min_v3_dphi": min_v3,
        "speed_ratio": speed_ratio,
        "best_eclipse_bh1": {"impact_b": best_ec1[0], "phase_rad": best_ec1[1], "depth": best_ec1[2], "frames": ec1_frames},
        "best_eclipse_bh2": {"impact_b": best_ec2[0], "phase_rad": best_ec2[1], "depth": best_ec2[2], "frames": ec2_frames},
        "flybys": [{"phase_rad": fb[1], "body": fb[2], "dist": fb[3], "v3_dphi": fb[4]} for fb in flybys],
        "rms_err": rms_err,
    }


def search_best_orbit(num_trials=900, seed=137):
    rng = random.Random(seed)
    best_score = -1e9
    best_bundle = None

    dt = 0.015
    steps_per_sample = 4   # sample dt = 0.06
    total_samples = 1600   # T_total = 96.0 sim units (~7 binary orbits)
    win_min = 240          # min window length (14.4 sim units)
    win_max = 660          # max window length (39.6 sim units ~ 2-3 binary orbits)
    margin = 48

    valid_runs = 0
    candidate_fits = 0
    for trial in range(num_trials):
        state = make_initial_state(rng)
        traj = []

        for s in range(total_samples):
            p1, p2, p3, v1, v2, v3 = state
            d12 = vnorm(vsub(p1, p2))
            d13 = vnorm(vsub(p1, p3))
            d23 = vnorm(vsub(p2, p3))
            r_max = max(vnorm(p1), vnorm(p2), vnorm(p3))
            if d12 < 2.52 or d13 < 1.92 or d23 < 1.62 or r_max > 4.48:
                break
            traj.append(state)
            for _ in range(steps_per_sample):
                state = rk4_step(state, dt)

        if len(traj) < win_min + 2 * margin + 10:
            continue
        valid_runs += 1

        # Search for near-recurrent sub-window in this chaotic run
        best_pair = None
        best_gap = 1e9
        max_i0 = len(traj) - win_min - margin
        for i0 in range(margin, max_i0, 12):
            p1_0, p2_0, p3_0, v1_0, v2_0, v3_0 = traj[i0]
            max_i1 = min(len(traj) - margin, i0 + win_max)
            for i1 in range(i0 + win_min, max_i1, 6):
                p1_1, p2_1, p3_1, v1_1, v2_1, v3_1 = traj[i1]
                pos_gap = (
                    vnorm(vsub(p1_1, p1_0))
                    + vnorm(vsub(p2_1, p2_0))
                    + 0.7 * vnorm(vsub(p3_1, p3_0))
                )
                vel_gap = (
                    vnorm(vsub(v1_1, v1_0))
                    + vnorm(vsub(v2_1, v2_0))
                    + 0.5 * vnorm(vsub(v3_1, v3_0))
                )
                gap = pos_gap + 0.45 * vel_gap
                if gap < best_gap:
                    best_gap = gap
                    best_pair = (i0, i1)

        if best_pair is None or best_gap > 3.5:
            continue

        i0, i1 = best_pair
        traj_p1 = [t[0] for t in traj]
        traj_p2 = [t[1] for t in traj]
        seg_p1 = traj_p1[i0 : i1 + 1]
        seg_p2 = traj_p2[i0 : i1 + 1]
        f1_base, f2_base, _, _ = fit_periodic_fourier(traj_p1, traj_p2, i0, i1, N_HARMONICS)
        # Quick pre-check of rotation-invariant geometric invariants before azimuth scan
        base_stats = verify_fourier_orbit(f1_base, f2_base, seg_p1, seg_p2, n_samples=400)
        if (
            base_stats["min_d12"] < MIN_D12
            or base_stats["min_d13"] < MIN_D13
            or base_stats["min_d23"] < MIN_D23
            or base_stats["max_r"] > MAX_R
            or len(base_stats["flybys"]) < 2
            or base_stats["rms_err"] > 0.25
        ):
            continue

        candidate_fits += 1
        # Exact SO(2) azimuth symmetry around Y: pick camera azimuth maximizing eclipse drama
        best_az_score = -1e9
        best_az = 0.0
        for k_az in range(24):
            az = 2.0 * math.pi * k_az / 24.0
            f1_r = rotate_fourier_y(f1_base, az)
            f2_r = rotate_fourier_y(f2_base, az)
            rp1 = rotate_pts_y(seg_p1, az)
            rp2 = rotate_pts_y(seg_p2, az)
            st = verify_fourier_orbit(f1_r, f2_r, rp1, rp2, n_samples=400)
            if not st["ok"]:
                continue
            b1 = st["best_eclipse_bh1"]["impact_b"]
            b2 = st["best_eclipse_bh2"]["impact_b"]
            ec_s = 0.0
            if b1 < 0.72:
                ec_s += 6.0 * (0.72 - b1) / 0.72
            if b2 < 0.55:
                ec_s += 5.0 * (0.55 - b2) / 0.55
            if b1 < 0.55 and b2 < 0.45:
                ec_s += 5.0
            if ec_s > best_az_score:
                best_az_score = ec_s
                best_az = az

        if best_az_score < 0.0:
            continue

        f1 = rotate_fourier_y(f1_base, best_az)
        f2 = rotate_fourier_y(f2_base, best_az)
        rp1 = rotate_pts_y(seg_p1, best_az)
        rp2 = rotate_pts_y(seg_p2, best_az)
        stats = verify_fourier_orbit(f1, f2, rp1, rp2, n_samples=1200)
        if not stats["ok"]:
            continue

        b1 = stats["best_eclipse_bh1"]["impact_b"]
        b2 = stats["best_eclipse_bh2"]["impact_b"]
        ec_score = 0.0
        if b1 < 0.72:
            ec_score += 6.0 * (0.72 - b1) / 0.72
        if b2 < 0.55:
            ec_score += 5.0 * (0.55 - b2) / 0.55
        if b1 < 0.55 and b2 < 0.45:
            ec_score += 5.0

        flyby_score = min(len(stats["flybys"]), 6) * 1.1
        # Reward chaotic orbits where NS visits BOTH BH1 and BH2 closely, and eclipses are well-separated in time
        dual_visit = 0.0
        if stats["min_d13"] < 2.8 and stats["min_d23"] < 3.0:
            dual_visit += 5.5
        dphi_ec = abs(stats["best_eclipse_bh1"]["phase_rad"] - stats["best_eclipse_bh2"]["phase_rad"])
        dphi_ec = min(dphi_ec, 2.0 * math.pi - dphi_ec)
        if b1 < 0.65 and b2 < 0.50 and dphi_ec > 1.0:
            dual_visit += 3.5
        dyn_score = min(stats["speed_ratio"], 3.5) * 2.2
        fidelity_penalty = -10.0 * stats["rms_err"] - 0.5 * best_gap
        margin_bonus = (
            min(stats["min_d12"] - MIN_D12, 0.35) * 1.0
            + min(stats["min_d13"] - MIN_D13, 0.30) * 1.0
            + min(stats["min_d23"] - MIN_D23, 0.30) * 1.0
            + min(MAX_R - stats["max_r"], 0.40) * 0.8
        )
        score = ec_score + dual_visit + flyby_score + dyn_score + fidelity_penalty + margin_bonus

        if score > best_score:
            stats_hi = verify_fourier_orbit(f1, f2, rp1, rp2, n_samples=2400)
            if stats_hi["ok"]:
                best_score = score
                best_bundle = (f1, f2, stats_hi, best_gap, trial, (i0, i1))

    print(f"Search summary: valid_runs={valid_runs}, candidate_fits={candidate_fits}")
    return best_bundle, valid_runs


def format_glsl_block(f1, f2, stats):
    lines = []
    lines.append(f"// Chaotic 3-body N-body Fourier orbit (M1={M1}, M2={M2}, M3={M3}, {N_HARMONICS} harmonics)")
    lines.append(f"// Verified invariants: min_d12={stats['min_d12']:.3f}, min_d13={stats['min_d13']:.3f}, "
                 f"min_d23={stats['min_d23']:.3f}, max_r={stats['max_r']:.3f}, RMS={stats['rms_err']:.4f}")
    lines.append(f"// Eclipses: BH1 impact b={stats['best_eclipse_bh1']['impact_b']:.3f} @ phi={stats['best_eclipse_bh1']['phase_rad']:.2f}, "
                 f"BH2 impact b={stats['best_eclipse_bh2']['impact_b']:.3f} @ phi={stats['best_eclipse_bh2']['phase_rad']:.2f}; "
                 f"flybys={len(stats['flybys'])}, NS speed ratio={stats['speed_ratio']:.2f}x")
    lines.append(f"const float ORBIT_REF_SEP = 3.85000; // Default BINARY_SEPARATION gives 1.0x exact verified orbit (mean d12={stats['mean_d12']:.3f})")
    omega_scale = (2.0 * math.pi / TARGET_PERIOD_SEC) / DEFAULT_ORBIT_SPEED
    lines.append(f"const float ORBIT_OMEGA_SCALE = {omega_scale:.6f}; // ~{TARGET_PERIOD_SEC:.0f}s period at BINARY_ORBIT_SPEED={DEFAULT_ORBIT_SPEED}")

    def emit_body(prefix, f):
        a0, ak, bk = f
        lines.append(f"const vec3 {prefix}_A0 = vec3({a0[0]:+.6f}, {a0[1]:+.6f}, {a0[2]:+.6f});")
        lines.append(f"const vec3 {prefix}_COS[{N_HARMONICS}] = vec3[{N_HARMONICS}](")
        for h in range(N_HARMONICS):
            comma = "," if h < N_HARMONICS - 1 else ""
            a = ak[h]
            lines.append(f"    vec3({a[0]:+.6f}, {a[1]:+.6f}, {a[2]:+.6f}){comma}")
        lines.append(");")
        lines.append(f"const vec3 {prefix}_SIN[{N_HARMONICS}] = vec3[{N_HARMONICS}](")
        for h in range(N_HARMONICS):
            comma = "," if h < N_HARMONICS - 1 else ""
            b = bk[h]
            lines.append(f"    vec3({b[0]:+.6f}, {b[1]:+.6f}, {b[2]:+.6f}){comma}")
        lines.append(");")

    emit_body("BH1_F", f1)
    emit_body("BH2_F", f2)
    return "\n".join(lines)


def main():
    bundle, valid_runs = search_best_orbit(num_trials=1800, seed=137)
    if bundle is None:
        print(f"ERROR: No valid orbit found (valid_runs={valid_runs})", file=sys.stderr)
        sys.exit(1)

    f1, f2, stats, gap, trial, (i0, i1) = bundle
    print(f"Found grandmaster chaotic 3-body orbit on trial #{trial} (valid runs: {valid_runs}, window: {i0}..{i1}, endpoint gap: {gap:.4f})")
    print(json.dumps(stats, indent=2))
    glsl = format_glsl_block(f1, f2, stats)
    out_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(out_dir, "trinary_orbit.json")
    glsl_path = os.path.join(out_dir, "trinary_orbit.glsl.inc")
    with open(json_path, "w") as fp:
        json.dump({"f1": f1, "f2": f2, "stats": stats}, fp, indent=2)
    with open(glsl_path, "w") as fp:
        fp.write(glsl + "\n")
    print(f"\nWrote {json_path} and {glsl_path}")
    print("\n--- GLSL SNIPPET ---")
    print(glsl)


if __name__ == "__main__":
    main()
