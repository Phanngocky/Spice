"""Generate detailed pedagogical diagrams for LT-lab08-lab09-lab10.md."""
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


def gen_lab08_sram_vlsa():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    # Left: V_Q(CR) curve & Read/Write stability criteria
    cr = np.linspace(0.8, 4.5, 200)
    u = 5.0 - 0.70
    vq_exact = u * (1.0 - np.sqrt(cr / (1.0 + cr)))
    vq_approx = u / (2.0 * cr)

    ax1.plot(cr, vq_exact, "b-", lw=2.2, label=r"Nghiem dong: $u[1 - \sqrt{CR/(1+CR)}]$")
    ax1.plot(cr, vq_approx, "r--", lw=1.6, label=r"Xap xi bac nhat: $u/(2\cdot CR)$ (sai 36% tai CR=2)")
    ax1.axhline(1.48, color="green", ls=":", lw=1.5, label=r"$V_M$ (Hold) $\approx 1{,}48\,$V (nguong lat)")
    ax1.axhline(0.70, color="gray", ls="-.", lw=1.2, label=r"$V_{tn0} = 0{,}70\,$V (tieu chi bao thu)")
    ax1.scatter([2.0], [u * (1 - np.sqrt(2.0 / 3.0))], color="blue", s=55, zorder=6)
    ax1.annotate(r"CR=2: $V_Q \approx 0{,}79\,$V", xy=(2.0, 0.79), xytext=(2.3, 1.05),
                 arrowprops=dict(arrowstyle="->", color="blue"), color="blue", fontsize=9)
    ax1.set_title("Hinh 8.1a: Dien ap dang doc $V_Q(CR)$ va Tieu chi on dinh")
    ax1.set_xlabel(r"Cell Ratio $CR = (W/L)_{driver} / (W/L)_{access}$")
    ax1.set_ylabel(r"$V_Q$ (V)")
    ax1.set_xlim(0.8, 4.5)
    ax1.set_ylim(0.2, 2.5)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="upper right", fontsize=8)

    # Right: Bitline discharge timescale (C_BL = 1 pF) + VLSA amplification
    t = np.linspace(0, 2.5, 400)
    # I_cell ~ 1.45 mA on 1 pF => dV/dt ~ 1.45 V/ns initially
    vbl_no_sa = np.maximum(5.0 - 1.45 * t * np.exp(-0.12 * t), 0.2)
    t_sa = np.linspace(0.11, 0.45, 100)
    v_so = 5.0 - 0.15 * np.exp((t_sa - 0.11) / 0.045)
    v_so = np.maximum(v_so, 0.0)

    ax2.plot(t, vbl_no_sa, "b-", lw=2.0, label=r"Khong SA: $V(bl)$ xa $C_{BL}=1\,$pF (~1,8-1,9 ns toi 2,5 V)")
    ax2.plot(t_sa, v_so, "r-", lw=2.2, label=r"Co VLSA: kich tai $\Delta V_{BL}=150\,$mV (~0,11 ns)")
    ax2.axhline(2.5, color="gray", ls=":", lw=1.2)
    ax2.scatter([0.11], [4.85], color="red", zorder=6)
    ax2.annotate(r"$\Delta V_{BL}=150\,$mV" "\n" r"tai $t \approx 0{,}11\,$ns", xy=(0.11, 4.85), xytext=(0.45, 4.3),
                 arrowprops=dict(arrowstyle="->", color="red"), color="red", fontsize=8.5)
    ax2.set_title(r"Hinh 8.1b: Thang thoi gian xa Bitline ($C_{BL}=1\,$pF) & VLSA")
    ax2.set_xlabel("Thoi gian sau khi bat WL (ns)")
    ax2.set_ylabel("Dien ap (V)")
    ax2.set_xlim(0, 2.3)
    ax2.set_ylim(-0.2, 5.4)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="lower left", fontsize=8)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt08_sram_butterfly_vlsa.png", bbox_inches="tight")
    plt.close(fig)


def gen_lab09_cla_fanin():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # Left: Fan-in load on P_i, G_i in CLG
    sigs = ["P0", "P1", "P2", "P3", "G0", "G1", "G2", "G3", "C0"]
    counts = [4, 6, 6, 4, 4, 3, 2, 1, 4]
    cols = ["#e74c3c" if c == 6 else "#3498db" for c in counts]
    bars = ax1.bar(sigs, counts, color=cols, edgecolor="black")
    for b, c in zip(bars, counts):
        ax1.text(b.get_x() + b.get_width() / 2, c + 0.15, f"{c}x\n({c*32}L)", ha="center", fontsize=8)
    ax1.set_title("Hinh 9.1a: So nhanh tai trong CLG (P1, P2 nang nhat: 192L)")
    ax1.set_xlabel("Tin hieu vao khoi CLG")
    ax1.set_ylabel("So nhanh AOI mac vao")
    ax1.set_ylim(0, 7.5)
    ax1.grid(True, axis="y", alpha=0.3)

    # Right: Sigma W comparison (RCA vs CLG fixed vs CLG equal-drive)
    configs = ["RCA 4-bit\n(112T)", "CLG co dinh\n8L/24L", "CLG cung\nsuc keo"]
    sw = [2112, 1152, 2288]
    b2 = ax2.bar(configs, sw, color=["#27ae60", "#2980b9", "#e67e22"], width=0.5, edgecolor="black")
    for b, v in zip(b2, sw):
        ax2.text(b.get_x() + b.get_width() / 2, v + 50, f"{v} L", ha="center", fontsize=9, fontweight="bold")
    ax2.set_title(r"Hinh 9.1b: Tong be rong $\Sigma W$ theo chien luoc dinh co")
    ax2.set_ylabel(r"$\Sigma W$ ($\lambda_{DR}$)")
    ax2.set_ylim(0, 2650)
    ax2.grid(True, axis="y", alpha=0.3)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt09_cla_clg_fanin.png", bbox_inches="tight")
    plt.close(fig)


def gen_lab10_alu_budget():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    # Left: Stacked timing budget (Baseline RCA vs Optional CLA)
    archs = ["Baseline RCA\n(404 T)", "Optional CLA\n(456 T, 8T XOR)"]
    tcq = np.array([144, 144])
    tadd = np.array([240, 150])
    tmux = np.array([95, 95])
    tnor4 = np.array([55, 55])
    tsetup = np.array([76, 76])
    tskew = np.array([40, 40])

    bottoms = np.zeros(2)
    segs = [
        (tcq, "t_c-q (144 ps)", "#3498db"),
        (tadd, "t_Adder (240 / 150 ps)", "#e74c3c"),
        (tmux, "t_MUX4 (95 ps)", "#f39c12"),
        (tnor4, "t_NOR4 (co Z, 55 ps)", "#9b59b6"),
        (tsetup, "t_setup (76 ps)", "#2ecc71"),
        (tskew, "t_skew (40 ps)", "#7f8c8d"),
    ]
    for vals, lbl, col in segs:
        ax1.bar(archs, vals, bottom=bottoms, color=col, width=0.45, label=lbl, edgecolor="white")
        bottoms += vals
    ax1.axhline(1000, color="red", ls="--", lw=1.5, label="Nguong muc tieu 1,0 GHz (1000 ps)")
    ax1.text(0, 665, "650 ps\n(1,54 GHz pre)", ha="center", fontsize=8.5, fontweight="bold")
    ax1.text(1, 575, "560 ps\n(1,79 GHz pre)", ha="center", fontsize=8.5, fontweight="bold")
    ax1.set_title("Hinh 10.1a: Ngan sach thoi gian Pre-layout (ke ca NOR4 co Z)")
    ax1.set_ylabel("Chu ky $T_{clk,\\min}$ (ps)")
    ax1.set_ylim(0, 1120)
    ax1.legend(loc="upper right", fontsize=7.5)
    ax1.grid(True, axis="y", alpha=0.3)

    # Right: 1-bit slice (alu_1b_slice, 88 T) layout scope
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis("off")
    ax2.set_title("Hinh 10.1b: Pham vi Layout lat cat 1-bit (`alu_1b_slice`, 88 T)")

    ax2.add_patch(patches.Rectangle((0.4, 5.0), 9.2, 0.5, fc="#5dade2", ec="black"))
    ax2.text(5.0, 5.25, "Vong/Thanh nguon VDD (Metal1/Metal2)", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
    ax2.add_patch(patches.Rectangle((0.4, 0.5), 9.2, 0.5, fc="#5dade2", ec="black"))
    ax2.text(5.0, 0.75, "Vong/Thanh nguon GND (Metal1/Metal2)", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")

    slice_blocks = [
        (0.6, 1.3, 2.2, 3.3, "#d6eaf8", "FA 1-bit\n(Mirror 28 T)"),
        (3.0, 1.3, 2.0, 3.3, "#fdebd0", "Logic 1-bit\nAND/OR/XOR\n(20 T)"),
        (5.2, 1.3, 1.9, 3.3, "#d5f5e3", "MUX 4:1\n(18 T)"),
        (7.3, 1.3, 2.1, 3.3, "#f5b7b1", "DFF Out\n(22 T)"),
    ]
    for x, y, w, h, c, txt in slice_blocks:
        ax2.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", fc=c, ec="black"))
        ax2.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8, fontweight="bold")

    ax2.text(5.0, 0.1, "Buoi 2: DRC (0 loi) + LVS (MATCH) + PEX (3 lan chay) cho lat cat 88 T",
             ha="center", fontsize=8.5, color="#1b4f72", fontweight="bold")

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt10_alu_critical_path_slice.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    gen_lab08_sram_vlsa()
    gen_lab09_cla_fanin()
    gen_lab10_alu_budget()
    print("Generated 3 diagrams for Lab 8, 9, 10 in Teacher_Book/images/")
