"""Verify PULSE(v1 v2 td tr tf ton per) sequences in Lab 3, 5, 6, 7."""
import pathlib
import re

WORKBOOK = pathlib.Path("02 - Student Workbook")


def eval_pulse(v1: float, v2: float, td: float, tr: float, tf: float, ton: float, per: float, t: float) -> float:
    if t < td:
        return v1
    tau = (t - td) % per
    if tau < tr:
        return v1 + (v2 - v1) * (tau / tr)
    if tau < tr + ton:
        return v2
    if tau < tr + ton + tf:
        return v2 + (v1 - v2) * ((tau - tr - ton) / tf)
    return v1


def parse_pulses(path: pathlib.Path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.search(r"(V\w+).*?PULSE\(([^)]+)\)", line, re.I)
        if m:
            name = m.group(1)
            vals = [float(x.replace("n", "e-9").replace("p", "e-12")) for x in m.group(2).split()]
            out[name] = vals
    return out


def main():
    # Lab 3 Ex3.1: 000 -> 111 at 2.5n, 7.5n, ..., 37.5n
    p3 = parse_pulses(WORKBOOK / "lab-03-cong-phuc-hop-aoi-oai-logical-effort.md")
    seq3 = []
    for k in range(8):
        t = (2.5 + 5.0 * k) * 1e-9
        bits = "".join("1" if eval_pulse(*p3[v], t) > 2.5 else "0" for v in ("Va", "Vb", "Vc"))
        seq3.append(bits)
    assert seq3 == [f"{i:03b}" for i in range(8)], f"Lab 3 seq mismatch: {seq3}"
    print("Lab 3 Ex3.1 PULSE sequence OK:", seq3)

    # Lab 5 Ex5.2: D edges must fall inside clk = 5V window
    p5 = parse_pulses(WORKBOOK / "lab-05-mach-tuan-tu-latch-va-flipflop.md")
    clk_at_30 = eval_pulse(*p5["Vclk"], 30.05e-9)
    clk_at_70 = eval_pulse(*p5["Vclk"], 70.15e-9)
    assert clk_at_30 > 2.5 and clk_at_70 > 2.5, f"Lab 5 D edges not in transparent phase: {clk_at_30}, {clk_at_70}"
    print("Lab 5 Ex5.2 PULSE phase alignment OK (clk@30n=%.2fV, clk@70n=%.2fV)" % (clk_at_30, clk_at_70))

    # Lab 6 Ex6.2: 000 -> 111 at 5n, 15n, ..., 75n
    p6 = parse_pulses(WORKBOOK / "lab-06-mach-cong-toan-phan-full-adder.md")
    seq6 = []
    for k in range(8):
        t = (5.0 + 10.0 * k) * 1e-9
        bits = "".join("1" if eval_pulse(*p6[v], t) > 2.5 else "0" for v in ("Va", "Vb", "Vcin"))
        seq6.append(bits)
    assert seq6 == [f"{i:03b}" for i in range(8)], f"Lab 6 seq mismatch: {seq6}"
    print("Lab 6 Ex6.2 PULSE sequence OK:", seq6)

    # Lab 7 Ex7.1: Precharge (clk=0) in 0-10n, Evaluate (clk=5) in 10.1-20n
    p7 = parse_pulses(WORKBOOK / "lab-07-logic-dong-dynamic-cmos.md")
    c_pre = eval_pulse(*p7["Vclk"], 5e-9)
    c_eval = eval_pulse(*p7["Vclk"], 15e-9)
    assert c_pre < 0.5 and c_eval > 4.5, f"Lab 7 clk phase wrong: pre={c_pre}, eval={c_eval}"
    print("Lab 7 Ex7.1 PULSE phase OK (clk@5n=%.2fV, clk@15n=%.2fV)" % (c_pre, c_eval))


if __name__ == "__main__":
    main()
