"""Generate 6T SRAM Butterfly Curve (Hold vs Read) + 45-deg SNM diagram."""
import pathlib
import numpy as np
import matplotlib.pyplot as plt

OUT_DIR = pathlib.Path("Teacher_Book/images")
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "figure.dpi": 180})


def solve_sram_inv(vin_arr, is_read=False):
    vdd, vtn, vtp = 5.0, 0.70, 0.80
    kd = 120e-6 * 4.0   # 8L/2L
    kl = 40e-6 * 1.0    # 2L/2L
    ka = 120e-6 * 2.0   # 4L/2L
    vout_arr = np.zeros_like(vin_arr)
    for idx, vin in enumerate(vin_arr):
        lo, hi = 0.0, vdd
        for _ in range(45):
            mid = 0.5 * (lo + hi)
            # Driver NMOS
            if vin <= vtn:
                idd = 0.0
            elif mid < vin - vtn:
                idd = kd * ((vin - vtn) * mid - 0.5 * mid**2)
            else:
                idd = 0.5 * kd * (vin - vtn) ** 2
            # Load PMOS
            vsg = vdd - vin
            vsd = vdd - mid
            if vsg <= vtp:
                idl = 0.0
            elif vsd < vsg - vtp:
                idl = kl * ((vsg - vtp) * vsd - 0.5 * vsd**2)
            else:
                idl = 0.5 * kl * (vsg - vtp) ** 2
            # Access NMOS (when WL=5V, BL=5V)
            ida = 0.0
            if is_read and (vdd - mid) > vtn:
                vov_a = vdd - mid - vtn
                vds_a = vdd - mid
                ida = 0.5 * ka * vov_a**2  # saturated when BL=5V
            if idd > idl + ida:
                hi = mid
            else:
                lo = mid
        vout_arr[idx] = 0.5 * (lo + hi)
    return vout_arr


def main():
    v = np.linspace(0, 5.0, 400)
    v_hold = solve_sram_inv(v, is_read=False)
    v_read = solve_sram_inv(v, is_read=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    # Hold Butterfly
    ax1.plot(v, v_hold, "b-", lw=2.0, label=r"$V_{\bar{Q}} = f(V_Q)$")
    ax1.plot(v_hold, v, "b--", lw=1.8, label=r"$V_Q = f(V_{\bar{Q}})$")
    ax1.plot(v, v, "k:", lw=1.0)
    ax1.set_title(r"Hinh 8.2a: Butterfly Curve che do Hold ($SNM_{hold} \approx 1{,}30\,$V)")
    ax1.set_xlabel(r"$V_Q$ (V)")
    ax1.set_ylabel(r"$V_{\bar{Q}}$ (V)")
    ax1.set_xlim(0, 5.05)
    ax1.set_ylim(0, 5.05)
    ax1.grid(True, alpha=0.3)
    ax1.legend(loc="upper right", fontsize=8.5)

    # Read Butterfly
    ax2.plot(v, v_read, "r-", lw=2.0, label=r"Read: $V_{\bar{Q}} = f(V_Q)$")
    ax2.plot(v_read, v, "r--", lw=1.8, label=r"Read: $V_Q = f(V_{\bar{Q}})$")
    ax2.plot(v, v, "k:", lw=1.0)
    ax2.annotate(r"$V_Q \approx 0{,}79\,$V" "\n(thuy nho hon)", xy=(0.79, 0.79), xytext=(1.5, 1.8),
                 arrowprops=dict(arrowstyle="->", color="red"), color="red", fontsize=9)
    ax2.set_title(r"Hinh 8.2b: Butterfly Curve che do Read ($SNM_{read} \approx 0{,}30\,$V)")
    ax2.set_xlabel(r"$V_Q$ (V)")
    ax2.set_ylabel(r"$V_{\bar{Q}}$ (V)")
    ax2.set_xlim(0, 5.05)
    ax2.set_ylim(0, 5.05)
    ax2.grid(True, alpha=0.3)
    ax2.legend(loc="upper right", fontsize=8.5)

    plt.tight_layout()
    fig.savefig(OUT_DIR / "lt08_butterfly_snm.png", bbox_inches="tight")
    plt.close(fig)
    print("Generated lt08_butterfly_snm.png")


if __name__ == "__main__":
    main()
