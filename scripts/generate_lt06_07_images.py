"""Generate detailed pedagogical diagrams for LT-lab06-lab07.md."""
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


def gen_lab06_mirror_rca():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.7))

    # Left: Critical path block diagram (Carry 2 stages vs Sum 3 stages)
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6)
    ax1.axis("off")
    ax1.set_title("Hinh 6.1a: Duong toi han trong Mirror Adder (28T)")

    boxes = [
        (0.5, 3.6, 2.2, 1.2, "#d6eaf8", "Khoi Carry (10T)\n5 NMOS + 5 PMOS\n(Cin sat Out)"),
        (3.5, 3.6, 1.8, 1.2, "#aed6f1", "INV Carry (2T)\n-> Cout"),
        (3.5, 1.2, 2.5, 1.3, "#fdebd0", "Khoi Sum (14T)\n7 NMOS + 7 PMOS\n(dung C_out_b)"),
        (7.0, 1.2, 2.0, 1.3, "#f9e79f", "INV Sum (2T)\n-> Sum"),
    ]
    for x, y, w, h, c, txt in boxes:
        ax1.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", fc=c, ec="black"))
        ax1.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8)

    ax1.annotate("", xy=(3.4, 4.2), xytext=(2.8, 4.2), arrowprops=dict(arrowstyle="->", lw=1.6, color="#1b4f72"))
    ax1.annotate("", xy=(4.7, 2.6), xytext=(3.1, 4.2), arrowprops=dict(arrowstyle="->", lw=1.6, color="#b7950b", connectionstyle="angle,angleA=0,angleB=90"))
    ax1.annotate("", xy=(6.9, 1.85), xytext=(6.1, 1.85), arrowprops=dict(arrowstyle="->", lw=1.6, color="#b7950b"))
    ax1.text(3.1, 4.4, r"$\overline{C_{out}}$", fontsize=9, color="#1b4f72", fontweight="bold")
    ax1.text(6.45, 2.05, r"$\overline{Sum}$", fontsize=9, color="#b7950b", fontweight="bold")
    ax1.text(0.5, 5.2, r"Cin -> Cout: 2 tang (nhanh hon)", fontsize=8.5, color="#1b4f72", fontweight="bold")
    ax1.text(0.5, 0.4, r"Cin -> Sum: 3 tang (qua $\overline{C_{out}} \to \overline{Sum} \to Sum$)", fontsize=8.5, color="#922b21", fontweight="bold")

    # Right: 4-bit RCA linear O(N) vs TG Adder O(N^2)
    N = np.arange(1, 5)
    t_rca = 65.0 * N  # illustrative linear growth
    t_tg = 38.0 * N * (N + 1) / 2.0  # illustrative O(N^2) unbuffered
    ax2.plot(N, t_rca, "b-o", lw=2.0, label=r"Mirror RCA (`28T`/bit): Tuyen tinh $O(N)$")
    ax2.plot(N, t_tg, "r--s", lw=2.0, label=r"TG Adder khong dem (`22T`/bit): $O(N^2)$")
    ax2.set_title(r"Hinh 6.1b: Tre chuoi RCA $N=1\dots 4$ (tuyen tinh vs $O(N^2)$)")
    ax2.set_xlabel("So bit $N$ cua bo cong")
    ax2.set_ylabel("Tre duong carry (ps, minh hoa)")
    ax2.set_xticks(N)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper left", fontsize=8.5)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt06_mirror_adder_rca.png", bbox_inches="tight")
    plt.close(fig)


def gen_lab07_domino_keeper():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.7))

    # Left: Precharge (0-10n) -> Evaluate (10-20n) + Charge Sharing
    t = np.linspace(0, 22, 500)
    clk = np.where((t >= 10.0) & (t < 20.0), 5.0, 0.0)
    vx_nokp = np.where(t < 11.0, 5.0, 2.94 + 2.06 * np.exp(-(t - 11.0) / 0.25))
    vx_kp = np.where(t < 11.0, 5.0, 5.0 - 0.9 * np.exp(-(t - 11.0) / 0.3) * (1 - np.exp(-(t - 11.0) / 0.8)))
    vx_kp = np.where(t < 11.0, 5.0, 2.94 + 2.06 * np.exp(-(t - 11.0) / 0.25) + 1.6 * (1 - np.exp(-(t - 11.0) / 1.5)))
    vx_kp = np.minimum(vx_kp, 5.0)

    ax1.axvspan(0, 10, color="#d6eaf8", alpha=0.35, label="Precharge (0-10 ns, CLK=0)")
    ax1.axvspan(10, 20, color="#fdebd0", alpha=0.35, label="Evaluate (10-20 ns, CLK=5V)")
    ax1.plot(t, clk, "k--", lw=1.2, label="V(clk)")
    ax1.plot(t, vx_nokp, "r-", lw=2.0, label=r"V(x) khong Keeper ($V_X' \approx 2{,}94\,$V)")
    ax1.plot(t, vx_kp, "g-", lw=2.0, label="V(x) co Keeper (phuc hoi muc cao)")
    ax1.axhline(2.27, color="purple", ls=":", lw=1.3, label=r"$V_M = 2{,}27\,$V (low-skew 16L/8L)")
    ax1.set_title("Hinh 7.1a: Pha Precharge/Evaluate (TD=10n) & Charge Sharing")
    ax1.set_xlabel("Thoi gian $t$ (ns)")
    ax1.set_ylabel("Dien ap (V)")
    ax1.set_xlim(0, 21)
    ax1.set_ylim(-0.3, 5.6)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="lower left", fontsize=7.5)

    # Right: Keeper trade-off (W_kp vs delay & droop)
    wkp = np.array([2, 4, 6, 8])
    t_eval = np.array([62, 74, 96, 145])  # illustrative ps, rising sharply near contention
    droop = np.array([1.75, 1.20, 0.80, 0.52])  # illustrative V droop

    l1 = ax2.plot(wkp, t_eval, "b-o", lw=2.0, label=r"Tre evaluate $t_{pd,eval}$ (ps)")
    ax2.set_xlabel(r"Be rong Keeper $W_{kp}$ ($\lambda_{DR}$)")
    ax2.set_ylabel(r"$t_{pd,eval}$ (ps)", color="b")
    ax2.set_xticks(wkp)
    ax2.set_ylim(40, 170)
    ax2.grid(True, alpha=0.3)

    ax2_r = ax2.twinx()
    l2 = ax2_r.plot(wkp, droop, "r--s", lw=2.0, label=r"Sut ap charge sharing $\Delta V_X$ (V)")
    ax2_r.set_ylabel(r"$\Delta V_X$ (V)", color="r")
    ax2_r.set_ylim(0.2, 2.1)

    lines = l1 + l2
    labels = [l.get_label() for l in lines]
    ax2.legend(lines, labels, loc="upper center", fontsize=8)
    ax2.set_title("Hinh 7.1b: Danh doi hai dai luong khi quet Keeper")

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt07_domino_charge_sharing_keeper.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    gen_lab06_mirror_rca()
    gen_lab07_domino_keeper()
    print("Generated 2 diagrams for Lab 6 and Lab 7 in Teacher_Book/images/")
