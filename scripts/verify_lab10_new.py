#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verification Script for VLSI Lab 10: Capstone 4-bit Registered ALU
MOSIS SCMOS C5N 0.5um (lambda = 0.30um, VDD = 5.0V)
"""

def main():
    print("=" * 75)
    print("VLSI LAB 10 - 4-BIT REGISTERED ALU VERIFICATION")
    print("MOSIS SCMOS C5N 0.5um (lambda = 0.30um, VDD = 5.0V)")
    print("=" * 75)

    # 1. EXACT TRANSISTOR COUNT RECONCILED FROM LABS 1-9
    print("\n[1] EXACT TRANSISTOR COUNT RECONCILIATION (NOT '358 T'!)")
    # Logic unit 4-bit:
    #   4 x AND (NAND2 4T + INV 2T) = 24 T
    #   4 x OR  (NOR2 4T  + INV 2T) = 24 T
    #   4 x XOR (xor_tg 8T, or 6T optimized) = 32 T (or 24 T)
    t_logic_8t = 24 + 24 + 32  # 80 T
    t_logic_6t = 24 + 24 + 24  # 72 T
    
    # MUX4 4-bit: 4 x mux4_tg (18T from Lab 4) = 72 T (NOT 64 T!)
    t_mux4 = 4 * 18  # 72 T
    
    # Output Register 4-bit: 4 x dff_ms_x1 (22T from Lab 5) = 88 T (NOT 72 T!)
    t_reg4 = 4 * 22  # 88 T
    
    # Flag Unit: NOR4 (8T) for Z + DFF_Z (22T) + DFF_Cout (22T) = 52 T (NOT 16 T!)
    t_flags = 8 + 22 + 22  # 52 T
    
    # Adder 4-bit:
    #   Baseline (Lab 6 mandatory): 4 x Mirror Adder (28T) = 112 T
    #   Optional (Lab 9): CLA 4-bit = 164 T (8T XOR) or 148 T (6T XOR)
    t_rca4 = 4 * 28  # 112 T
    t_cla4_8t = 164
    
    tot_baseline_rca = t_rca4 + t_logic_8t + t_mux4 + t_reg4 + t_flags
    tot_cla_8t = t_cla4_8t + t_logic_8t + t_mux4 + t_reg4 + t_flags
    tot_cla_6t = 148 + t_logic_6t + t_mux4 + t_reg4 + t_flags
    
    print(f"  Logic Unit (4-bit AND/OR/XOR): {t_logic_8t} T (with 8T XOR) or {t_logic_6t} T (with 6T XOR)")
    print(f"  MUX4 4-bit (4 x 18T mux4_tg):  {t_mux4} T (old text said 64 T)")
    print(f"  Output Reg (4 x 22T dff_ms):   {t_reg4} T (old text said 72 T)")
    print(f"  Flag Unit (NOR4 8T + 2x22T):   {t_flags} T (old text said 16 T)")
    print(f"  Adder 4-bit:                   {t_rca4} T (Baseline RCA, Lab 6) | {t_cla4_8t} T (Optional CLA, Lab 9)")
    print(f"  -> TOTAL (Baseline RCA, 8T XOR): {tot_baseline_rca} Transistors")
    print(f"  -> TOTAL (Optional CLA, 8T XOR): {tot_cla_8t} Transistors (or {tot_cla_6t} T with 6T XOR)")
    print("  Note: If 1-bit slice layout is drawn (Ex10.6): 1 FA (28T) + 1 Logic slice (20T) + 1 MUX4 (18T) + 1 DFF (22T) = 88 T.")

    # 2. TEST PROGRAM VERIFICATION (INCLUDING Cin = 1 CASE)
    print("\n[2] ALU 4-BIT TEST PROGRAM VERIFICATION")
    cmds = [
        ("ADD (5+3+0)",    0b00, 0b0101, 0b0011, 0),
        ("ADD ovf (12+4)", 0b00, 0b1100, 0b0100, 0),
        ("ADD Cin=1(7+8+1)",0b00,0b0111, 0b1000, 1),
        ("AND (10 & 12)",  0b01, 0b1010, 0b1100, 0),
        ("OR  (10 | 5)",   0b10, 0b1010, 0b0101, 0),
        ("XOR (9 ^ 9)",    0b11, 0b1001, 0b1001, 0),
    ]
    print("| Op               | OP |  A   |  B   | Cin | OUT  | Cout | Z |")
    print("|:-----------------|:--:|:----:|:----:|:---:|:----:|:----:|:-:|")
    for name, op, a, b, cin in cmds:
        if op == 0b00:
            res = a + b + cin
            out = res & 0xF
            cout = (res >> 4) & 1
        elif op == 0b01:
            out = a & b
            cout = 0
        elif op == 0b10:
            out = a | b
            cout = 0
        else:
            out = a ^ b
            cout = 0
        z = 1 if out == 0 else 0
        print(f"| {name:16} | {op:02b} | {a:04b} | {b:04b} |  {cin}  | {out:04b} |  {cout}   | {z} |")

    # 3. TIMING BUDGET (USING AUDITED LAB 4, 5, 6, 9 VALUES)
    print("\n[3] TIMING BUDGET (PRE-LAYOUT ESTIMATES, TO BE VERIFIED IN SPICE)")
    t_cq = 144.0     # Lab 5 audited DFF (ps)
    t_setup = 76.0   # Lab 5 audited DFF (ps)
    t_mux4 = 95.0    # Lab 4 audited MUX4 >= 2*t_pd,TG (ps)
    t_nor4 = 55.0    # Rough NOR4 flag Z path (ps)
    t_skew = 40.0    # Clock skew budget (ps)
    
    # With RCA4 (~240 ps) vs CLA4 (~150 ps for A,B->S3)
    t_rca_comb = 240.0
    t_cla_comb = 150.0
    
    T_min_rca = t_cq + t_rca_comb + t_mux4 + t_nor4 + t_setup + t_skew
    T_min_cla = t_cq + t_cla_comb + t_mux4 + t_nor4 + t_setup + t_skew
    
    print(f"  Using audited Lab 5 DFF: t_c-q = {t_cq:.0f} ps, t_setup = {t_setup:.0f} ps")
    print(f"  Critical path (with NOR4 flag Z): t_c-q + t_adder + t_MUX4 + t_NOR4 + t_setup + t_skew")
    print(f"  - Baseline RCA 4-bit: T_min ≈ {T_min_rca:.0f} ps -> f_max ≈ {1000.0/T_min_rca:.2f} GHz (pre-layout)")
    print(f"  - Optional CLA 4-bit: T_min ≈ {T_min_cla:.0f} ps -> f_max ≈ {1000.0/T_min_cla:.2f} GHz (pre-layout)")
    print("  Note: Post-layout PEX increases delays by ~30-50%; f_max >= 1.0 GHz is a TARGET to verify, not guaranteed!")

    # 4. IR-DROP ORDER OF MAGNITUDE
    print("\n[4] POWER RING IR-DROP ORDER OF MAGNITUDE")
    # Assume Metal 2 Rs ≈ 0.08 Ohm/sq, ring perimeter ≈ 1 mm = 1000 um, width = 7.2 um -> ~139 squares -> R_total ≈ 11 Ohm
    r_sheet = 0.08
    perim = 1000.0
    w_ring = 7.2
    r_ring = r_sheet * (perim / w_ring)
    # Parallel two sides from pad -> effective R ≈ R_ring / 4 ≈ 2.8 - 10 Ohm
    print(f"  Full ring perimeter R ≈ {r_ring:.1f} Ω (effective R_eff ≈ 3 - 10 Ω depending on pad placement).")
    print("  If peak switching current I_peak = 10 - 20 mA -> IR-drop ≈ 30 - 200 mV.")
    print("  Must be measured via R_ring_model * I_peak(Vdd) in SPICE rather than assumed < 50 mV.")

if __name__ == '__main__':
    main()
