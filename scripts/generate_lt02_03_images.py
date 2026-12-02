"""Generate detailed pedagogical diagrams for LT-lab02-lab03.md."""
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


def gen_lab02_nand_nor_euler():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    # Left: NAND2 Stick Diagram with Euler Path A-B & 6-lambda Poly spacing
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6)
    ax1.axis("off")
    ax1.set_title(r"Hinh 2.1a: Stick Diagram `nand2_x1` (Euler A-B, Poly-Poly $\geq 6\lambda_{DR}$)")

    ax1.add_patch(patches.Rectangle((0.5, 5.0), 9.0, 0.5, fc="#5dade2", ec="black"))
    ax1.text(5.0, 5.25, "Metal1 VDD", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)
    ax1.add_patch(patches.Rectangle((0.5, 0.4), 9.0, 0.5, fc="#5dade2", ec="black"))
    ax1.text(5.0, 0.65, "Metal1 GND", ha="center", va="center", color="white", fontweight="bold", fontsize=8.5)

    ax1.add_patch(patches.Rectangle((0.8, 3.0), 8.4, 1.8, fc="#fef9e7", ec="#d4ac0d", ls="--"))
    ax1.text(1.0, 4.55, "N-Well", fontsize=8, color="#9a7d0a", fontweight="bold")

    # P-diff (12 lambda) & N-diff (8 lambda)
    ax1.add_patch(patches.Rectangle((1.6, 3.3), 6.8, 0.95, fc="#f5b041", ec="black"))
    ax1.text(1.8, 3.77, "P-diff (Wp=12L)", ha="left", va="center", fontsize=7.5)
    ax1.add_patch(patches.Rectangle((1.6, 1.4), 6.8, 0.75, fc="#58d68d", ec="black"))
    ax1.text(1.8, 1.77, "N-diff (Wn=8L)", ha="left", va="center", fontsize=7.5)

    # Two Poly gates A and B
    ax1.add_patch(patches.Rectangle((3.5, 1.1), 0.4, 3.5, fc="#e74c3c", ec="black"))
    ax1.text(3.7, 2.75, "A", ha="center", va="center", fontsize=9, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#e74c3c"))
    ax1.add_patch(patches.Rectangle((6.0, 1.1), 0.4, 3.5, fc="#e74c3c", ec="black"))
    ax1.text(6.2, 2.75, "B", ha="center", va="center", fontsize=9, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#e74c3c"))

    # Contacts & Metal1 routing: PMOS (VDD - A - Out - B - VDD), NMOS (Out - A - Xn - B - GND)
    ax1.plot([2.4, 2.4], [3.8, 5.0], "b-", lw=2)
    ax1.plot([7.6, 7.6], [3.8, 5.0], "b-", lw=2)
    ax1.plot([7.6, 7.6], [0.9, 1.77], "b-", lw=2)
    # Out node
    ax1.plot([4.95, 4.95, 2.4, 2.4], [3.77, 2.5, 2.5, 1.77], "b-", lw=2.2)
    for cx, cy in [(2.4, 3.77), (4.95, 3.77), (7.6, 3.77), (2.4, 1.77), (7.6, 1.77)]:
        ax1.plot(cx, cy, "ks", ms=5)
    ax1.text(5.1, 2.55, "Out", fontsize=8.5, color="#1b4f72", fontweight="bold")
    ax1.text(4.95, 1.15, "Xn (khong contact)", ha="center", fontsize=7.5, color="#1e8449")
    ax1.annotate("", xy=(3.9, 4.5), xytext=(6.0, 4.5),
                 arrowprops=dict(arrowstyle="<->", color="#1b4f72", lw=1.2))
    ax1.text(4.95, 4.65, r"$\geq 6\lambda_{DR}$ (co contact Out)", ha="center", fontsize=7.5, color="#1b4f72")

    # Right: Sizing & Delay comparison bar chart (NAND2 vs NOR2)
    gates = ["INV_X1\n(16L)", "NAND2\n(40L)", "NOR2\n(56L)"]
    cin_rel = [1.0, 1.25, 1.75]
    sum_w = [16, 40, 56]
    x = np.arange(len(gates))
    w = 0.35
    b1 = ax2.bar(x - w / 2, sum_w, w, color="#3498db", label=r"Tong be rong $\Sigma W$ ($\lambda_{DR}$)")
    ax2.set_ylabel(r"$\Sigma W$ ($\lambda_{DR}$)", color="#2980b9")
    ax2.set_xticks(x)
    ax2.set_xticklabels(gates)
    ax2.set_ylim(0, 68)
    for rect in b1:
        ax2.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 1.5,
                 f"{int(rect.get_height())}L", ha="center", fontsize=8.5, color="#2980b9")

    ax2_r = ax2.twinx()
    b2 = ax2_r.bar(x + w / 2, cin_rel, w, color="#e67e22", label=r"$C_{in}$ tuong doi (x INV_X1)")
    ax2_r.set_ylabel(r"$C_{in} / C_{in,inv}$", color="#d35400")
    ax2_r.set_ylim(0, 2.2)
    for rect in b2:
        ax2_r.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 0.05,
                   f"{rect.get_height():.2f}x", ha="center", fontsize=8.5, color="#d35400")

    ax2.set_title("Hinh 2.1b: Cung suc keo ($t_{pd,worst} \\approx 33.8\\,$ps) nhung $\\Sigma W, C_{in}$ khac nhau")
    ax2.grid(True, axis="y", alpha=0.3)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt02_nand_nor_euler.png", bbox_inches="tight")
    plt.close(fig)


def gen_lab03_aoi21_le():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    # Left: Logical Effort t_pd vs h (why h must use C_in of the gate itself!)
    h = np.linspace(1, 5, 100)
    tau = 20.0  # illustrative ps
    p_inv = 1.0
    p_aoi = 2.25
    g_aoi_a = 2.0
    g_aoi_c = 1.75

    d_inv = tau * (1.0 * h + p_inv)
    d_aoi_a = tau * (g_aoi_a * h + p_aoi)
    d_aoi_c = tau * (g_aoi_c * h + p_aoi)

    ax1.plot(h, d_inv, "k-", lw=2.0, label=r"`INV_X1` ($g=1{,}00$, do doc $= \tau_{LE}$)")
    ax1.plot(h, d_aoi_c, "g--", lw=2.0, label=r"`AOI21` chan C ($g_C=1{,}75$, do doc $= 1{,}75\tau_{LE}$)")
    ax1.plot(h, d_aoi_a, "b-", lw=2.0, label=r"`AOI21` chan A/B ($g_A=2{,}00$, do doc $= 2{,}00\tau_{LE}$)")
    ax1.set_title(r"Hinh 3.1a: Hoi quy $t_{pd}(h)$ voi $h = C_L / C_{in,\text{chinh chan}}$")
    ax1.set_xlabel(r"Electrical Effort $h = C_L / C_{in,\text{gate}}$")
    ax1.set_ylabel(r"$t_{pd}$ (don vi $\tau_{LE}$, minh hoa $\tau_{LE}=20\,$ps)")
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="upper left", fontsize=8)

    # Right: Path delay D(N) = N * F^(1/N) + N * p_inv for F=50 and F=64
    N = np.arange(1, 8)
    for F, col, ls in [(50, "#2980b9", "-o"), (64, "#c0392b", "--s")]:
        D = N * (F ** (1.0 / N)) + N * 1.0
        ax2.plot(N, D, ls, color=col, lw=1.8, label=f"F = {F} (toi uu N = 3)")
    ax2.axvline(3, color="gray", ls=":", lw=1.2)
    ax2.annotate(r"$\hat{f} \approx 3{,}59$ khi $p_{inv}=1$" "\n" r"($D(N)$ phang quanh $\hat{N}=3$)",
                 xy=(3, 3 * (64**(1/3) + 1)), xytext=(3.6, 26),
                 arrowprops=dict(arrowstyle="->", color="#c0392b"), fontsize=8.5, color="#c0392b")
    ax2.set_title(r"Hinh 3.1b: Tong tre chuan hoa $D(N) = N(F^{1/N} + p_{inv})$")
    ax2.set_xlabel("So tang dem $N$")
    ax2.set_ylabel(r"Tong tre $D$ (don vi $\tau_{LE}$)")
    ax2.set_ylim(10, 60)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper right", fontsize=8.5)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt03_aoi21_euler_le.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    gen_lab02_nand_nor_euler()
    gen_lab03_aoi21_le()
    print("Generated 2 diagrams for Lab 2 and Lab 3 in Teacher_Book/images/")
