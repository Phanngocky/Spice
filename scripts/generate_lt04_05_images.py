"""Generate detailed pedagogical diagrams for LT-lab04-lab05.md."""
import pathlib
import numpy as np
import matplotlib.pyplot as plt

OUT_DIR = pathlib.Path("Teacher_Book/images")
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "figure.dpi": 180,
})


def gen_lab04_rtg_chain():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    # Left: R_TG(V_in) with and without body effect
    vin = np.linspace(0.05, 4.95, 500)
    vdd = 5.0
    kn, kp = 120e-6 * 2.0, 40e-6 * 6.0  # 240 uA/V^2
    vtn0, vtp0 = 0.70, 0.80
    gn_p, phi2 = 0.40, 0.70
    gp_p = 0.50

    # Without body effect
    vovn_0 = np.maximum(vdd - vin - vtn0, 0.0)
    vovp_0 = np.maximum(vin - vtp0, 0.0)
    gn_0 = kn * vovn_0
    gp_0 = kp * vovp_0
    rtg_0 = 1.0 / np.maximum(gn_0 + gp_0, 1e-9)

    # With body effect
    vtn_b = vtn0 + gn_p * (np.sqrt(phi2 + vin) - np.sqrt(phi2))
    vtp_b = vtp0 + gp_p * (np.sqrt(phi2 + (vdd - vin)) - np.sqrt(phi2))
    vovn_b = np.maximum(vdd - vin - vtn_b, 0.0)
    vovp_b = np.maximum(vin - vtp_b, 0.0)
    rtg_b = 1.0 / np.maximum(kn * vovn_b + kp * vovp_b, 1e-9)

    ax1.plot(vin, rtg_0 / 1e3, "b--", lw=1.8, label=r"$R_{TG}$ bo qua body effect ($\approx 1{,}19\,$k$\Omega$)")
    ax1.plot(vin, rtg_b / 1e3, "r-", lw=2.2, label=r"$R_{TG}$ co body effect ($\approx 1{,}55\,$k$\Omega$ giua dai)")
    ax1.axhline(0.49, color="gray", ls=":", lw=1.3, label=r"Sai lam $969\parallel 992 \approx 0{,}49\,$k$\Omega$")
    ax1.set_title(r"Hinh 4.1a: Dien tro tuong duong $R_{TG}(V_{in})$ ($4\lambda/12\lambda$)")
    ax1.set_xlabel(r"$V_{in}$ (V)")
    ax1.set_ylabel(r"$R_{TG}$ (k$\Omega$)")
    ax1.set_xlim(0, 5.0)
    ax1.set_ylim(0.3, 2.5)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="upper right", fontsize=8)

    # Right: Elmore O(N^2) chain delay
    N = np.arange(1, 7)
    elmore_factor = N * (N + 1) / 2.0
    ax2.plot(N, elmore_factor, "bo-", lw=2.0, label=r"Chuoi $N$ TG khong dem: $N(N+1)/2$")
    ax2.plot(N, N, "g--s", lw=1.7, label=r"Tuyen tinh $N$ (neu co bo dem)")
    for n, f in zip(N, elmore_factor):
        ax2.text(n, f + 0.7, f"{int(f)}x", ha="center", fontsize=8.5, color="#1b4f72")
    ax2.set_title(r"Hinh 4.1b: Tre chuoi TG khong dem tang theo $O(N^2)$")
    ax2.set_xlabel("So tang TG noi tiep $N$")
    ax2.set_ylabel(r"He so tre tuong doi ($t_N / t_1$)")
    ax2.set_ylim(0, 24)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper left", fontsize=8.5)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt04_tg_rtg_mux2.png", bbox_inches="tight")
    plt.close(fig)


def gen_lab05_timing_metastability():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # Left: Setup/Hold/c-q timing diagram
    t = np.linspace(0, 10, 500)
    clk = 2.5 * (1 + np.tanh((t - 5.0) / 0.15))
    clk_n = 5.0 - 2.5 * (1 + np.tanh((t - 5.35) / 0.15))
    d_sig = 2.5 * (1 + np.tanh((t - 3.6) / 0.15))
    q_sig = 2.5 * (1 + np.tanh((t - 6.4) / 0.18))

    ax1.plot(t, clk + 12, "b-", lw=1.8, label="CLK")
    ax1.plot(t, clk_n + 12, "c--", lw=1.3, label="CLK_n (tre INV)")
    ax1.plot(t, d_sig + 6, "g-", lw=1.8, label="D (suon on dinh truoc t_setup)")
    ax1.plot(t, q_sig, "r-", lw=1.8, label="Q")

    ax1.axvline(5.0, color="blue", ls=":", lw=1.2)
    ax1.axvline(3.6, color="green", ls=":", lw=1.0)
    ax1.axvline(6.4, color="red", ls=":", lw=1.0)
    ax1.axvspan(3.6, 5.0, color="#abebc6", alpha=0.35)
    ax1.axvspan(5.0, 5.6, color="#f9e79f", alpha=0.45)
    ax1.text(4.3, 9.2, r"$t_{setup}$", ha="center", fontsize=9, color="#1e8449", fontweight="bold")
    ax1.text(5.3, 9.2, r"$t_{hold}$", ha="center", fontsize=9, color="#b7950b", fontweight="bold")
    ax1.annotate("", xy=(6.4, 2.5), xytext=(5.0, 2.5),
                 arrowprops=dict(arrowstyle="<->", color="red", lw=1.4))
    ax1.text(5.7, 3.0, r"$t_{c-q}$", ha="center", fontsize=9, color="red", fontweight="bold")

    ax1.set_title("Hinh 5.1a: Cua so $t_{setup}$, $t_{hold}$ va $t_{c-q}$ cua DFF")
    ax1.set_xlabel("Thoi gian (don vi minh hoa)")
    ax1.set_yticks([2.5, 8.5, 14.5])
    ax1.set_yticklabels(["Q", "D", "CLK/CLK_n"])
    ax1.set_xlim(1, 9)
    ax1.set_ylim(-0.5, 18)
    ax1.legend(loc="upper left", fontsize=7.5)

    # Right: t_c-q push-out curve for setup measurement
    dt = np.linspace(40, 200, 300)
    tcq_nom = 144.0
    tcq = tcq_nom + 14.4 * np.exp(-(dt - 76.0) / 14.0)
    ax2.plot(dt, tcq, "b-", lw=2.0, label=r"$t_{c-q}(\Delta t)$")
    ax2.axhline(tcq_nom, color="gray", ls="--", lw=1.1, label=r"$t_{c-q,nom} \approx 144\,$ps")
    ax2.axhline(tcq_nom * 1.10, color="red", ls=":", lw=1.3, label=r"Moc +10% push-out ($158{,}4\,$ps)")
    ax2.scatter([76.0], [tcq_nom * 1.10], color="red", zorder=6)
    ax2.annotate(r"$t_{setup} \approx 76\,$ps", xy=(76.0, tcq_nom * 1.10), xytext=(95, 175),
                 arrowprops=dict(arrowstyle="->", color="red"), color="red", fontsize=9, fontweight="bold")
    ax2.axvspan(40, 62, color="#f5b7b1", alpha=0.4)
    ax2.text(51, 210, "Vung truot\n/ Metastable", ha="center", fontsize=8, color="#922b21")

    ax2.set_title("Hinh 5.1b: Duong cong push-out 10% xac dinh $t_{setup}$")
    ax2.set_xlabel(r"Khoang cach $\Delta t = t_{CLK} - t_D$ (ps)")
    ax2.set_ylabel(r"$t_{c-q}$ (ps)")
    ax2.set_ylim(135, 240)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper right", fontsize=8)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt05_dff_timing_metastability.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    gen_lab04_rtg_chain()
    gen_lab05_timing_metastability()
    print("Generated 2 diagrams for Lab 4 and Lab 5 in Teacher_Book/images/")
