"""Generate detailed pedagogical diagrams for LT-lab00-lab01.md."""
import pathlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = pathlib.Path("Teacher_Book/images")
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "figure.dpi": 180,
})


def gen_lab00_pulse_bode():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))

    # Left: RC step response + PULSE parameters
    R, C = 10e3, 2e-9  # tau = 20 us
    tau = R * C
    t = np.linspace(0, 140e-6, 1400)
    td = 20e-6
    ton = 60e-6
    vin = np.where((t >= td) & (t < td + ton), 5.0, 0.0)
    vout = np.zeros_like(t)
    m_chg = (t >= td) & (t < td + ton)
    vout[m_chg] = 5.0 * (1.0 - np.exp(-(t[m_chg] - td) / tau))
    v_peak = 5.0 * (1.0 - np.exp(-ton / tau))
    m_dis = t >= (td + ton)
    vout[m_dis] = v_peak * np.exp(-(t[m_dis] - td - ton) / tau)

    ax1.plot(t * 1e6, vin, "k--", lw=1.4, label=r"$V_{in}$ (PULSE: TD=20us, Ton=60us)")
    ax1.plot(t * 1e6, vout, "b-", lw=2.0, label=r"$V_{out} = v_C(t)$ ($\tau=20\,\mu$s)")
    t50 = (td + tau * np.log(2)) * 1e6
    t10 = (td + tau * np.log(1 / 0.9)) * 1e6
    t90 = (td + tau * np.log(1 / 0.1)) * 1e6
    ax1.plot([td * 1e6, t50], [2.5, 2.5], "r:", lw=1.3)
    ax1.scatter([t50], [2.5], color="red", zorder=5)
    ax1.annotate(r"$t_{50} = \tau\ln 2 \approx 13.86\,\mu$s", xy=(t50, 2.5), xytext=(t50 + 8, 1.8),
                 arrowprops=dict(arrowstyle="->", color="red"), color="red", fontsize=9)
    ax1.hlines([0.5, 4.5], td * 1e6, [t10, t90], colors="green", linestyles="dotted", lw=1.1)
    ax1.annotate(r"$t_r = t_{10-90} \approx 2.2\tau$", xy=(t90, 4.5), xytext=(t90 - 2, 3.6),
                 arrowprops=dict(arrowstyle="->", color="green"), color="green", fontsize=9)
    ax1.annotate("TD = 20 us", xy=(20, 0.2), xytext=(2, 1.2),
                 arrowprops=dict(arrowstyle="->", color="black"), fontsize=9)
    ax1.set_title("Hinh 0.1a: Tham so PULSE & dap ung qua do RC")
    ax1.set_xlabel(r"Thoi gian $t$ ($\mu$s)")
    ax1.set_ylabel("Dien ap (V)")
    ax1.set_ylim(-0.3, 5.6)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="lower right", fontsize=8)

    # Right: Bode plot
    f = np.logspace(2, 6, 500)
    fc = 1.0 / (2 * np.pi * tau)
    w_tau = 2 * np.pi * f * tau
    mag_db = -10 * np.log10(1 + w_tau**2)
    phase_deg = -np.degrees(np.arctan(w_tau))

    ax2.semilogx(f, mag_db, "b-", lw=2.0, label="Bien do |H(jf)| (dB)")
    ax2.axvline(fc, color="red", ls="--", lw=1.2, label=f"fc = {fc/1e3:.2f} kHz (-3 dB)")
    ax2.scatter([fc], [-3.01], color="red", zorder=5)
    ax2.annotate("-20 dB/dec", xy=(fc * 10, -20), xytext=(fc * 12, -12),
                 arrowprops=dict(arrowstyle="->", color="blue"), color="blue", fontsize=9)
    ax2.set_title("Hinh 0.1b: Bieu do Bode mach RC thong thap")
    ax2.set_xlabel("Tan so f (Hz)")
    ax2.set_ylabel("Bien do (dB)", color="b")
    ax2.grid(True, which="both", alpha=0.3)

    ax2_p = ax2.twinx()
    ax2_p.semilogx(f, phase_deg, "m-.", lw=1.5, label="Pha (do)")
    ax2_p.scatter([fc], [-45.0], color="m", zorder=5)
    ax2_p.set_ylabel("Pha (do)", color="m")
    ax2_p.set_ylim(-95, 5)
    ax2.legend(loc="lower left", fontsize=8)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt00_pulse_bode.png", bbox_inches="tight")
    plt.close(fig)


def gen_lab01_iv_clm():
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    vds = np.linspace(0, 5.0, 400)
    kp, wl, vtn, lam = 120e-6, 2.0, 0.70, 0.05

    for vgs, col in [(2.0, "#7f8c8d"), (3.0, "#2980b9"), (4.0, "#27ae60"), (5.0, "#c0392b")]:
        vov = vgs - vtn
        ids = np.where(
            vds < vov,
            kp * wl * (vov * vds - 0.5 * vds**2) * (1 + lam * vds),
            0.5 * kp * wl * vov**2 * (1 + lam * vds),
        )
        ax.plot(vds, ids * 1e3, color=col, lw=2.0, label=f"V_GS = {vgs:.0f} V (V_ov = {vov:.1f} V)")

    vds_sat = np.linspace(0, 4.3, 200)
    ids_sat = 0.5 * kp * wl * vds_sat**2 * (1 + lam * vds_sat)
    ax.plot(vds_sat, ids_sat * 1e3, "k--", lw=1.5, label=r"Ranh gioi bao hoa ($V_{DS} = V_{GS} - V_{tn}$)")

    # Mark V_GS=3V points (3V, 5V) vs wrong V_GS=5V, V_DS=3V
    i3_3 = 0.5 * kp * wl * (2.3**2) * (1 + lam * 3.0) * 1e3
    i3_5 = 0.5 * kp * wl * (2.3**2) * (1 + lam * 5.0) * 1e3
    ax.scatter([3.0, 5.0], [i3_3, i3_5], color="#2980b9", s=55, zorder=6)
    ax.annotate(r"Dung: $V_{GS}=3$V ($V_{DS}=3$V, $5$V)", xy=(3.0, i3_3), xytext=(1.5, i3_3 + 0.55),
                arrowprops=dict(arrowstyle="->", color="#2980b9"), color="#2980b9", fontsize=9)

    vov5 = 4.3
    i5_3 = kp * wl * (vov5 * 3.0 - 0.5 * 3.0**2) * (1 + lam * 3.0) * 1e3
    ax.scatter([3.0], [i5_3], color="#c0392b", marker="X", s=80, zorder=6)
    ax.annotate(r"Sai: $V_{GS}=5$V, $V_{DS}=3$V (con trong Triode!)", xy=(3.0, i5_3), xytext=(0.4, i5_3 + 0.35),
                arrowprops=dict(arrowstyle="->", color="#c0392b"), color="#c0392b", fontsize=9)

    ax.set_title(r"Hinh 1.1: Dac tuyen $I_D$-$V_{DS}$ NMOS ($W/L = 4\lambda/2\lambda$) & Vung do $\lambda_{CLM}$")
    ax.set_xlabel(r"$V_{DS}$ (V)")
    ax.set_ylabel(r"$I_D$ (mA)")
    ax.set_xlim(0, 5.1)
    ax.set_ylim(0, 3.0)
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left", fontsize=8.5)
    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt01_mosfet_iv_clm.png", bbox_inches="tight")
    plt.close(fig)


def solve_vtc(kn, kp, vtn, vtp_abs, vdd=5.0, lam=0.02):
    vin_arr = np.linspace(0, vdd, 600)
    vout_arr = np.zeros_like(vin_arr)
    for idx, vin in enumerate(vin_arr):
        # Solve Idn(vin, vout) = Idp(vin, vout) by bisection on vout in [0, vdd]
        lo, hi = 0.0, vdd
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            # NMOS
            if vin <= vtn:
                idn = 0.0
            elif mid < vin - vtn:
                idn = kn * ((vin - vtn) * mid - 0.5 * mid**2) * (1 + lam * mid)
            else:
                idn = 0.5 * kn * (vin - vtn) ** 2 * (1 + lam * mid)
            # PMOS
            vsg = vdd - vin
            vsd = vdd - mid
            if vsg <= vtp_abs:
                idp = 0.0
            elif vsd < vsg - vtp_abs:
                idp = kp * ((vsg - vtp_abs) * vsd - 0.5 * vsd**2) * (1 + lam * vsd)
            else:
                idp = 0.5 * kp * (vsg - vtp_abs) ** 2 * (1 + lam * vsd)
            if idn > idp:
                hi = mid
            else:
                lo = mid
        vout_arr[idx] = 0.5 * (lo + hi)
    return vin_arr, vout_arr


def gen_lab01_vtc_nm():
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    vin, vout_3 = solve_vtc(120e-6 * 2.0, 40e-6 * 6.0, 0.70, 0.80)
    _, vout_1 = solve_vtc(120e-6 * 2.0, 40e-6 * 2.0, 0.70, 0.80)

    ax.plot(vin, vout_3, "b-", lw=2.2, label=r"$W_p/W_n = 3$ ($12\lambda/4\lambda$, $V_M \approx 2.45\,$V)")
    ax.plot(vin, vout_1, "g--", lw=1.7, label=r"$W_p/W_n = 1$ ($4\lambda/4\lambda$, $V_M$ dich trai $\approx 1.98\,$V)")
    ax.plot(vin, vin, "k:", lw=1.1, label=r"$V_{out} = V_{in}$")

    # Find V_M, V_IL, V_IH for Wp/Wn=3
    idx_vm = np.argmin(np.abs(vout_3 - vin))
    vm = vin[idx_vm]
    slope = np.gradient(vout_3, vin)
    idx_vil = np.argmin(np.abs(slope[:idx_vm] + 1.0))
    idx_vih = idx_vm + np.argmin(np.abs(slope[idx_vm:] + 1.0))
    vil, vih = vin[idx_vil], vin[idx_vih]

    ax.scatter([vm, vil, vih], [vout_3[idx_vm], vout_3[idx_vil], vout_3[idx_vih]], color="red", zorder=6)
    ax.annotate(f"$V_M \\approx {vm:.2f}\\,$V", xy=(vm, vm), xytext=(vm + 0.35, vm + 0.35),
                arrowprops=dict(arrowstyle="->", color="red"), color="red", fontsize=9)
    ax.annotate(f"$V_{{IL}} \\approx {vil:.2f}\\,$V\n(slope = -1)", xy=(vil, vout_3[idx_vil]), xytext=(0.5, 4.0),
                arrowprops=dict(arrowstyle="->", color="red"), color="red", fontsize=8.5)
    ax.annotate(f"$V_{{IH}} \\approx {vih:.2f}\\,$V\n(slope = -1)", xy=(vih, vout_3[idx_vih]), xytext=(3.3, 1.3),
                arrowprops=dict(arrowstyle="->", color="red"), color="red", fontsize=8.5)

    # Region labels A..E
    for x_r, lbl in [(0.3, "A"), (1.3, "B"), (2.45, "C"), (3.5, "D"), (4.6, "E")]:
        ax.text(x_r, 0.18, lbl, ha="center", fontweight="bold", color="#34495e",
                bbox=dict(boxstyle="circle,pad=0.2", fc="#ecf0f1", ec="#95a5a6"))

    ax.set_title("Hinh 1.2: Dac tuyen VTC 5 vung (A-E), $V_M$ va Le nhieu ($NM_L, NM_H$)")
    ax.set_xlabel(r"$V_{in}$ (V)")
    ax.set_ylabel(r"$V_{out}$ (V)")
    ax.set_xlim(0, 5.05)
    ax.set_ylim(-0.1, 5.2)
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper right", fontsize=8.5)
    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt01_inverter_vtc_nm.png", bbox_inches="tight")
    plt.close(fig)


def gen_lab01_latchup_stick():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # Left: Cross-section + Latch-up
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 5.5)
    ax1.axis("off")
    ax1.set_title("Hinh 1.3a: Mat cat ngang CMOS & Phong ngua Latch-up")

    ax1.add_patch(patches.Rectangle((0.3, 0.5), 9.4, 3.2, fc="#d6eaf8", ec="black", lw=1.2))
    ax1.text(2.2, 1.0, "P-Substrate", fontsize=9, fontweight="bold", color="#1b4f72")
    ax1.add_patch(patches.Rectangle((5.0, 1.6), 4.5, 2.1, fc="#fdebd0", ec="black", lw=1.2))
    ax1.text(7.2, 1.85, "N-Well", fontsize=9, fontweight="bold", color="#7e5109")

    # Diffusions
    diffs = [
        (0.7, 3.2, 0.8, 0.5, "#58d68d", "P+ tap\n(GND)"),
        (1.8, 3.2, 0.9, 0.5, "#f1948a", "N+\n(S)"),
        (3.3, 3.2, 0.9, 0.5, "#f1948a", "N+\n(D)"),
        (5.4, 3.2, 0.9, 0.5, "#58d68d", "P+\n(D)"),
        (6.9, 3.2, 0.9, 0.5, "#58d68d", "P+\n(S)"),
        (8.3, 3.2, 0.8, 0.5, "#f1948a", "N+ tap\n(VDD)"),
    ]
    for x, y, w, h, c, lbl in diffs:
        ax1.add_patch(patches.Rectangle((x, y), w, h, fc=c, ec="black"))
        ax1.text(x + w / 2, y + 0.8, lbl, ha="center", va="bottom", fontsize=7.5)

    # Gates
    ax1.add_patch(patches.Rectangle((2.65, 3.85), 0.7, 0.25, fc="#e74c3c", ec="black"))
    ax1.add_patch(patches.Rectangle((6.25, 3.85), 0.7, 0.25, fc="#e74c3c", ec="black"))
    ax1.text(3.0, 4.25, "Poly (In)", ha="center", fontsize=8, color="#c0392b")
    ax1.text(6.6, 4.25, "Poly (In)", ha="center", fontsize=8, color="#c0392b")

    # Parasitic p-n-p-n arrow
    ax1.annotate("Thyristor ky sinh p-n-p-n\n(giam R_sub, R_well bang Tap)",
                 xy=(4.9, 2.5), xytext=(2.8, 2.2),
                 arrowprops=dict(arrowstyle="<->", color="#922b21", lw=1.6),
                 fontsize=8, color="#922b21", fontweight="bold")

    # Right: Stick Diagram inv_x1 (H = 40 lambda)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis("off")
    ax2.set_title(r"Hinh 1.3b: Stick Diagram `inv_x1` ($H_{cell} = 40\lambda_{DR}$, ray $6\lambda_{DR}$)")

    # VDD and GND rails
    ax2.add_patch(patches.Rectangle((0.5, 5.0), 9.0, 0.55, fc="#5dade2", ec="black"))
    ax2.text(5.0, 5.27, r"Metal1 VDD (rong $\geq 6\lambda_{DR}$)", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
    ax2.add_patch(patches.Rectangle((0.5, 0.4), 9.0, 0.55, fc="#5dade2", ec="black"))
    ax2.text(5.0, 0.67, r"Metal1 GND (rong $\geq 6\lambda_{DR}$)", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)

    # N-Well background
    ax2.add_patch(patches.Rectangle((0.8, 2.9), 8.4, 1.9, fc="#fef9e7", ec="#d4ac0d", ls="--"))
    ax2.text(1.0, 4.55, "N-Well", fontsize=8, color="#9a7d0a", fontweight="bold")

    # P-diff (Wp = 12 lambda) & N-diff (Wn = 4 lambda)
    ax2.add_patch(patches.Rectangle((2.5, 3.2), 5.0, 1.1, fc="#f5b041", ec="black"))
    ax2.text(3.3, 3.75, "P-diff\n(Wp=12L)", ha="center", va="center", fontsize=8)
    ax2.add_patch(patches.Rectangle((2.5, 1.4), 5.0, 0.6, fc="#58d68d", ec="black"))
    ax2.text(3.3, 1.7, "N-diff (Wn=4L)", ha="center", va="center", fontsize=8)

    # Poly gate
    ax2.add_patch(patches.Rectangle((4.8, 1.1), 0.4, 3.6, fc="#e74c3c", ec="black"))
    ax2.text(5.0, 2.6, "Poly (In)", ha="center", va="center", fontsize=8,
             bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#e74c3c"))

    # Output Metal1 connecting Drain P to Drain N
    ax2.add_patch(patches.Rectangle((6.5, 1.55), 0.45, 2.35, fc="#2e86c1", ec="black"))
    ax2.text(7.8, 2.7, "Out (Metal1)", fontsize=8.5, color="#1b4f72", fontweight="bold")

    # Contacts
    for cx, cy in [(2.8, 3.75), (6.72, 3.75), (2.8, 1.7), (6.72, 1.7)]:
        ax2.plot(cx, cy, "ks", ms=5)
    ax2.plot([2.8, 2.8], [3.75, 5.0], "b-", lw=2)
    ax2.plot([2.8, 2.8], [0.95, 1.7], "b-", lw=2)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt01_latchup_stick.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    gen_lab00_pulse_bode()
    gen_lab01_iv_clm()
    gen_lab01_vtc_nm()
    gen_lab01_latchup_stick()
    print("Generated 4 diagrams in Teacher_Book/images/")
