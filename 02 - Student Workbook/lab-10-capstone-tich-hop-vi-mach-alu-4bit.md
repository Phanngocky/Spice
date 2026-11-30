# THỰC HÀNH THIẾT KẾ VLSI — BÀI 10 (CAPSTONE PROJECT)
# TÍCH HỢP VI MẠCH 4-BIT REGISTERED ALU VÀ XÁC THỰC VẬT LÝ LÁT CẮT 1-BIT

---
**Bộ môn:** Điện tử – Viễn thông | **Khoa:** Điện – Điện tử  
**Trường:** Đại học Sư phạm Kỹ thuật – Đại học Đà Nẵng  
**Thời lượng:** 2 buổi thực hành ($2 \times 135$ phút tại phòng máy, kết hợp Pre-lab & bảo vệ đồ án)  
**Công cụ sử dụng:** Electric VLSI Design System (v9.07+), LTspice XVII / LTspice 2025  
**Công nghệ tham chiếu:** MOSIS SCMOS SUBMICRON C5N 0.5µm ($\lambda = 0.30\,\mu\text{m}$, $L_{min} = 0.60\,\mu\text{m}$, $V_{DD} = 5.0\,\text{V}$)  
---

## 1. MỤC TIÊU BÀI THỰC HÀNH (CAPSTONE)

Sau khi hoàn thành đồ án kết thúc học phần này, sinh viên có khả năng:
1. **Tích hợp hệ thống Datapath đồng bộ 4-bit (`alu_4b_reg`):** Ghép nối phân cấp Khối cộng 4-bit (mặc định dùng `full_adder_1b` từ Bài 6 ghép RCA 4-bit; tùy chọn nâng cao dùng `cla_adder_4b` từ Bài 9), Khối Logic 4-bit (`AND`, `OR`, `XOR`), Khối chọn lệnh `mux4_4b`, Thanh ghi ngõ ra `dff_reg4` và Khối cờ trạng thái (`C_out`, `Z`).
2. **Kiểm chứng chức năng đa chu kỳ trên LTspice:** Thiết lập testbench tự viết, chạy mô phỏng chuỗi 6 lệnh (bao gồm `ADD` có $C_{in}=1$, `ADD` tràn, `AND`, `OR`, `XOR`) ở tần số $200\,\text{MHz}$ ($T = 5\,\text{ns}$) và đối chiếu kết quả đồng bộ theo sườn lên `CLK`.
3. **Phân tích Ngân sách Thời gian (Timing Closure) & Kiểm chứng $f_{max}$:** Thiết lập phép quét chu kỳ `.step param Tclk` để tìm tần số hoạt động cực đại thực tế (đánh giá mục tiêu $f_{max} \ge 1,0\,\text{GHz}$) và giải thích đóng góp của đường tới hạn qua khối cộng + `MUX4` + `NOR4` cờ `Z`.
4. **Thiết kế Layout, LVS và PEX cho Lát cắt 1-bit (`alu_1b_slice`):** Thực hiện Mask Layout hoàn chỉnh cho một lát cắt 1-bit (gồm 1 FA + 1 Logic slice + 1 MUX4 + 1 DFF), đạt 0 lỗi DRC, NCC `MATCH` và trích xuất ký sinh PEX đánh giá suy giảm tốc độ hậu layout, kèm ước lượng sụt áp $IR\text{-drop}$ qua mô hình điện trở vòng nguồn.

---

## 2. KẾ THỪA VÀ BẢNG PHỤ THUỘC IP TOÀN KHÓA

| Khối IP | Nguồn bài thực hành | Trạng thái bài nguồn | Cách sử dụng trong Bài 10 |
| :--- | :--- | :---: | :--- |
| `inv_x1`, `nand2_x1`, `nor2_x1` | Bài 1, Bài 2 | Bắt buộc | Dùng trực tiếp cho khối Logic và cờ `Z` (`NOR4`) |
| `dff_ms_x1` ($22\text{T}$) | Bài 5 | Bắt buộc | Dùng ghép `dff_reg4` ($4\times$) và thanh ghi cờ ($2\times$) |
| `full_adder_1b` ($28\text{T}$) & `xor_tg` | Bài 6 | Bắt buộc | **Mặc định:** ghép 4 tầng thành RCA 4-bit ($112\text{T}$); dùng `xor_tg` cho khối Logic |
| `tg_gate`, `mux2_tg`, `mux4_tg` ($18\text{T}$) | Bài 4 | Tùy chọn | Dùng bản dựng sẵn trong gói thư viện (hoặc tự dựng lại) cho `mux4_4b` |
| `cla_adder_4b` | Bài 9 | Tùy chọn | Phương án nâng cao thay thế RCA 4-bit (nêu hệ số cải thiện đo được) |
| Thư viện mô hình SPICE | Bài 0 | Bắt buộc | `C5_models.txt` (sao chép vào thư mục làm việc `lab10_MSSV_HoTen/`) |

**Sản phẩm bàn giao:**
- Schematic cấp chip `alu_4b_reg{sch}` + kết quả mô phỏng chuỗi 6 lệnh và quét `.step param Tclk`.
- Layout lát cắt 1-bit `alu_1b_slice{lay}` đạt **0 lỗi DRC**, **NCC MATCH** và kết quả mô phỏng Post-layout PEX + ước lượng $IR\text{-drop}$.

---

## 3. CƠ SỞ LÝ THUYẾT KIẾN TRÚC VÀ ĐÓNG KHÉP THỜI GIAN

### 3.1. Kiến trúc Vi mạch Registered ALU 4-bit (`alu_4b_reg`)

![Kiến trúc vi mạch Registered ALU 4-bit](images/alu_4bit_top_architecture.png)
*Hình 10.1: Sơ đồ kiến trúc đường dữ liệu đồng bộ của ALU 4-bit (`alu_4b_reg`)*

1. **Bảng mã lệnh và Quy ước Cờ trạng thái (`OP[1:0]`):**
   Các cờ `C_out` và `Z` được tính toán **trước** thanh ghi ngõ ra (từ bus kết quả tổ hợp `res[3:0]` và `adder_cout`), sau đó được chốt đồng thời vào `DFF_Cout` và `DFF_Z` cùng sườn lên `CLK` với `OUT[3:0]` (tránh bị trễ lệch 1 chu kỳ so với `OUT`).

   | `OP[1:0]` | Phép toán | Biểu thức `res[3:0]` | Cờ `C_out` | Cờ Zero (`Z`) |
   | :---: | :---: | :--- | :---: | :---: |
   | **`00`** | **ADD** | $A + B + C_{in}$ | `adder_cout` (tràn phép cộng) | $1$ nếu `res[3:0] == 0000` |
   | **`01`** | **AND** | $A \text{ AND } B$ | $0$ | $1$ nếu `res[3:0] == 0000` |
   | **`10`** | **OR** | $A \text{ OR } B$ | $0$ | $1$ nếu `res[3:0] == 0000` |
   | **`11`** | **XOR** | $A \oplus B$ | $0$ | $1$ nếu `res[3:0] == 0000` |

2. **Thống nhất cấu trúc `mux4_4b`:** Sử dụng 4 tế bào `mux4_tg` từ Bài 4 (mỗi tế bào là cây phân cấp 3 `mux2_tg` = $18\text{T}$, không phải $16\text{T}$).

### 3.2. Phân tích Ngân sách Thời gian (Timing Budget)

Giả sử các ngõ vào `A[3:0], B[3:0], C_in, OP[1:0]` được cấp từ các thanh ghi đồng bộ bên ngoài có cùng đặc tính thời gian `dff_ms_x1` ($t_{c-q}, t_{setup}$ từ Bài 5). Đường tới hạn dài nhất xảy ra ở phép cộng **ADD** đi qua bộ cộng + `MUX4` + cổng `NOR4` tạo cờ `Z`:
$$T_{clk,min} = t_{c-q} + t_{adder} + t_{MUX4} + t_{NOR4} + t_{setup} + t_{skew}$$
- Tần số hoạt động tối đa: $f_{max} = \frac{1}{T_{clk,min}}$.
- Lưu ý: Mục tiêu $f_{max} \ge 1,0\,\text{GHz}$ là **giả thuyết cần kiểm chứng bằng mô phỏng SPICE và PEX**, vì điện dung ký sinh sau layout thường làm $T_{clk,min}$ tăng thêm $30 - 50$%.

### 3.3. Lát cắt 1-bit (`alu_1b_slice`) và Sụt áp Nguồn ($IR\text{-drop}$)

- **Phạm vi Layout chuẩn:** Để vừa với thời lượng thực hành và đảm bảo chất lượng PEX, sinh viên thực hiện Mask Layout đầy đủ cho **lát cắt 1-bit** (`alu_1b_slice`: 1 `full_adder_1b` + 1 bit Logic + 1 `mux4_tg` + 1 `dff_ms_x1`), nối theo hàng ngang với ray nguồn `vdd`/`gnd` chung và định tuyến 2 tầng kim loại (Metal 1 ngang, Metal 2 dọc). Layout toàn chip 4-bit là phần mở rộng tùy chọn.
- **Phương pháp đánh giá $IR\text{-drop}$:** Nguồn áp SPICE lý tưởng luôn cho sụt áp $0\,\text{mV}$. Để ước lượng sụt áp thực tế trên vòng/thanh cấp nguồn kim loại, ta tính điện trở vòng $R_{ring} = R_s \cdot \frac{L_{wire}}{W_{wire}}$ (với điện trở vuông $R_s \approx 0,08\,\Omega/\square$) rồi nhân với đỉnh dòng tiêu thụ `I_peak(Vdd)` đo được từ SPICE: $\Delta V_{IR} \approx R_{eff} \cdot I_{peak}$.

---

## 4. CÂU HỎI CHUẨN BỊ TRƯỚC KHI ĐẾN LỚP (PRE-LAB)

> [!IMPORTANT]
> Sinh viên phải hoàn thành toàn bộ phần tính toán dưới đây vào **Mục 7.2.a** trước khi vào phòng máy để phục vụ **Cổng kiểm tra Pre-lab (10 phút đầu giờ)**.

1. **Tự đếm số lượng Transistor toàn vi mạch ALU 4-bit (và lát cắt 1-bit):**
   - Dựa vào số transistor chuẩn đã kiểm chứng từ các bài trước (`inv_x1` = $2\text{T}$, `nand2`/`nor2` = $4\text{T}$, `xor_tg` = $8\text{T}$, `mux4_tg` = $18\text{T}$, `dff_ms_x1` = $22\text{T}$, `full_adder_1b` = $28\text{T}$, `NOR4` = $8\text{T}$), hãy tự lập bảng tính tổng số transistor cho:
     * Khối Logic 4-bit, `mux4_4b`, `dff_reg4`, Khối cờ (`NOR4` + `DFF_Z` + `DFF_Cout`), và Khối cộng 4-bit (phương án mặc định RCA 4-bit; tùy chọn thêm CLA 4-bit).
     * Lát cắt 1-bit (`alu_1b_slice`: 1 FA + 1 Logic 1-bit + 1 `mux4_tg` + 1 `dff_ms_x1`).
2. **Lập bảng dự đoán 6 lệnh kiểm thử ALU:**
   - Tính tay giá trị $OUT[3:0]$, cờ $C_{out}$ và cờ $Z$ cho chuỗi 6 lệnh sau:
     1) `OP = 00` (ADD): $A=0101_2\,(5), B=0011_2\,(3), C_{in}=0$.
     2) `OP = 00` (ADD tràn): $A=1100_2\,(12), B=0100_2\,(4), C_{in}=0$.
     3) `OP = 00` (ADD có $C_{in}=1$): $A=0111_2\,(7), B=1000_2\,(8), C_{in}=1$.
     4) `OP = 01` (AND): $A=1010_2\,(10), B=1100_2\,(12)$.
     5) `OP = 10` (OR): $A=1010_2\,(10), B=0101_2\,(5)$.
     6) `OP = 11` (XOR): $A=1001_2\,(9), B=1001_2\,(9)$.
3. **Ước lượng Ngân sách Thời gian từ số đo các bài trước:**
   - Sử dụng các giá trị $t_{c-q}, t_{setup}$ đo được ở **Bài 5**, $t_{MUX4}$ ở **Bài 4**, và $t_{adder}$ ở **Bài 6** (hoặc Bài 9), cộng thêm ước lượng $t_{NOR4} \approx 55\,\text{ps}$ và $t_{skew} = 40\,\text{ps}$ để tính $T_{clk,min}$ và $f_{max}$ dự kiến trước layout.

---

## 5. KẾ HOẠCH PHÂN BỔ THỜI LƯỢNG IN-LAB (2 BUỔI $\times$ 135 PHÚT)

| Buổi | Phân đoạn | Nội dung thực hiện | Thời lượng |
| :---: | :--- | :--- | :---: |
| **Buổi 1** | **Kiểm tra đầu giờ** | Cổng kiểm tra Pre-lab (bảng đếm T, 6 lệnh test và ngân sách thời gian) | 10 phút |
| | **Ex10.1–10.3** | Dựng Schematic `logic_unit_4b`, `mux4_4b`, `dff_reg4` và `flag_unit` trên Electric | 45 phút |
| | **Ex10.4** | Tích hợp `alu_4b_reg{sch}`, gán Export cấp chip, kiểm tra `F5` đạt 0 lỗi | 25 phút |
| | **Ex10.5** | Tự viết testbench LTspice chạy 6 lệnh ($200\,\text{MHz}$, $T=5\,\text{ns}$) và quét `.step param Tclk` tìm $f_{max}$ | 45 phút |
| | **Tổng kết B1** | Xác nhận dạng sóng 6 lệnh và $f_{max}$ Pre-layout | 10 phút |
| **Buổi 2** | **Ex10.6** | Thiết kế Layout lát cắt 1-bit `alu_1b_slice{lay}` (dựa trên khung chuẩn), chạy DRC (0 lỗi) và NCC (`MATCH`) | 75 phút |
| | **Ex10.7** | Trích xuất PEX cho `alu_1b_slice`, mô phỏng lại $T_{clk,min}$ hậu layout và ước lượng $IR\text{-drop}$ | 45 phút |
| | **Nghiệm thu B2** | Tổng hợp bảng đối chuẩn và ký nghiệm thu đồ án tại bàn | 15 phút |

---

## 6. NỘI DUNG THỰC HÀNH TẠI LỚP (IN-LAB)

### Ex10.1 – Ex10.4: Dựng Schematic Phân cấp Vi mạch `alu_4b_reg{sch}` (Electric VLSI)

1. **Ex10.1 (`logic_unit_4b{sch}`):** Đặt 4 cổng `AND` (`nand2 + inv`), 4 cổng `OR` (`nor2 + inv`) và 4 cổng `xor_tg` (từ Bài 6). Xuất `and_out[3:0], or_out[3:0], xor_out[3:0]`. Tạo Icon.
2. **Ex10.2 (`mux4_4b{sch}`):** Đặt 4 instance `mux4_tg{ic}` (mỗi tế bào $18\text{T}$) chọn giữa kết quả `adder`, `and`, `or`, `xor` qua 2 bit `op[1:0]`. Tạo Icon.
3. **Ex10.3 (`dff_reg4{sch}` & `flag_unit{sch}`):**
   - `dff_reg4`: ghép 4 `dff_ms_x1{ic}` dùng chung `clk`.
   - `flag_unit`: dùng cổng `NOR4` ($8\text{T}$) nối vào bus tổ hợp `res[3:0]` (**trước** thanh ghi) để tạo `z_comb`, sau đó dùng 2 `dff_ms_x1{ic}` chốt `z_comb` và `adder_cout` theo `clk` thành `z_flag` và `cout_flag`.
4. **Ex10.4 (`alu_4b_reg{sch}`):** Ghép `rca_4b` (4 `full_adder_1b`, hoặc tùy chọn `cla_adder_4b`), `logic_unit_4b`, `mux4_4b`, `dff_reg4`, `flag_unit`. Gán Export cấp chip: `a[3:0], b[3:0], cin, op[1:0], clk` (Input), `out[3:0], cout_flag, z_flag` (Output), `vdd, gnd`. Nhấn `F5` đạt 0 lỗi.

- **Sản phẩm Ex10.1–10.4:** Hệ thống Schematic phân cấp hoàn chỉnh đạt 0 lỗi `F5`.

---

### Ex10.5: Mô phỏng Chuỗi 6 Lệnh & Quét Tần số $f_{max}$ (LTspice)

1. Xuất Netlist cho `alu_4b_reg{sch}`, thêm `.include "C5_models.txt"`, nguồn `Vdd = 5.0V`, tải `20fF` trên mỗi ngõ ra.
2. **Khởi tạo DFF:** Dùng `.ic` đặt trạng thái ban đầu các thanh ghi ngõ ra về `0` trước chu kỳ đầu tiên.
3. **Chạy chuỗi 6 lệnh ở $200\,\text{MHz}$ ($T = 5\,\text{ns}$, $t_r = t_f = 100\,\text{ps}$):**
   - Thiết lập nguồn xung cho `a[3:0], b[3:0], cin, op[1:0]` thay đổi giữa các chu kỳ $5\,\text{ns}$, kích thích `clk` cạnh lên tại `2.5n, 7.5n, 12.5n, 17.5n, 22.5n, 27.5n` (mô phỏng `.tran 0 35n 0 10p`).
   - Dùng `.meas FIND` đọc `V(out[3:0]), V(cout_flag), V(z_flag)` sau mỗi sườn lên `clk` và đối chiếu với 6 lệnh Pre-lab.
4. **Quét tìm $f_{max}$ bằng `.step param Tclk`:**
   - Trên lệnh xấu nhất (`ADD` tràn `1100 + 0100` hoặc `0111 + 1000 + 1` làm toàn bộ bit tổng và cờ `Z, Cout` cùng lật), quét chu kỳ xung nhịp:
     ```spice
     .step param Tclk LIST 1.2n 1.0n 0.9n 0.8n 0.7n 0.6n 0.5n
     ```
   - Xác định chu kỳ nhỏ nhất $T_{clk,min}$ mà cả `out[3:0], cout_flag, z_flag` đều chốt đúng mức logic mong muốn $\implies f_{max,pre} = 1 / T_{clk,min}$.

- **Sản phẩm Ex10.5:** Dạng sóng 6 lệnh đúng 100% và đồ thị/bảng quét tìm $T_{clk,min}$ Pre-layout.

---

### Ex10.6: Thiết kế Layout Lát cắt 1-bit `alu_1b_slice{lay}`, DRC & LVS (Electric VLSI)

1. Tạo Cell `alu_1b_slice{sch}` (gồm 1 `full_adder_1b` + 1 bit Logic + 1 `mux4_tg` + 1 `dff_ms_x1`) và Cell Layout tương ứng `alu_1b_slice{lay}`.
2. Đặt 2 thanh ray nguồn `vdd` và `gnd` (bề rộng $\ge 6\lambda_{DR}$), bố trí các tế bào con thẳng hàng theo luồng dữ liệu (Dataflow: FA / Logic $\to$ MUX4 $\to$ DFF), định tuyến bằng Metal 1 ngang và Metal 2 dọc.
3. Đặt đầy đủ $N^+$-Well Tap và $P^+$-Substrate Tap.
4. Chạy DRC (`F5` / `Tools -> DRC -> Check Hierarchically`): đạt **0 errors found**.
5. Chạy NCC LVS (`Tools -> NCC -> Schematic and Layout Views Look the Same`): đạt **MATCH** cho toàn bộ lát cắt 1-bit.

- **Sản phẩm Ex10.6:** Layout `alu_1b_slice{lay}` đạt 0 lỗi DRC và NCC MATCH.

---

### Ex10.7: Trích xuất Ký sinh PEX & Đánh giá $IR\text{-drop}$ (LTspice)

1. Trích xuất Netlist ký sinh PEX cho `alu_1b_slice` (`Tools -> Simulation (SPICE) -> Write SPICE Deck with Parasitics...`).
2. Chạy lại mô phỏng đo trễ đường tới hạn trên lát cắt 1-bit sau layout ($t_{c-q,pex}, t_{comb,pex}, t_{setup,pex}$) để ước lượng $f_{max,pex}$ thực tế và so sánh với mục tiêu $1,0\,\text{GHz}$.
3. **Ước lượng $IR\text{-drop}$:** Dùng `.meas tran I_peak MAX (-I(Vdd))` đo dòng đỉnh khi chuyển mạch trong lát cắt 1-bit (nhân 4 cho 4-bit), kết hợp công thức điện trở đường nguồn $R_{eff} = R_s \cdot \frac{L}{W}$ (giả sử $R_s \approx 0,08\,\Omega/\square$, chiều rộng dây nguồn $W = 24\lambda = 7,2\,\mu\text{m}$) để tính độ sụt áp $\Delta V_{IR} = R_{eff} \cdot I_{peak}$.

- **Sản phẩm Ex10.7:** Bảng đối chuẩn Pre-layout vs Post-layout PEX và báo cáo ước lượng $IR\text{-drop}$.

---

## 7. HƯỚNG DẪN HOÀN THIỆN SAU BUỔI HỌC (POST-LAB)

### 7.1. Báo cáo Tổng kết & Slide Bảo vệ Đồ án
1. Hoàn thiện Datasheet kỹ thuật của vi mạch (tổng số transistor, tần số $f_{max}$ Pre/Post-layout, phân tích nguyên nhân chênh lệch so với ước lượng Pre-lab).
2. *(Tùy chọn nâng cao):* Mở rộng ghép 4 lát cắt 1-bit kèm thanh ghi cờ thành Layout cấp chip `alu_4b_reg{lay}` có vòng nguồn đôi Power Ring.

### 7.2. Phiếu nghiệm thu Capstone (Nộp kèm file mô phỏng & thư viện `.jelib`)

```
========================================================================================
                        PHIẾU NGHIỆM THU CAPSTONE: BÀI 10
            TÍCH HỢP VI MẠCH 4-BIT REGISTERED ALU & LÁT CẮT 1-BIT
Họ và Tên: ..................................................... MSSV: .................
Lớp: ....................................... Nhóm/Bàn: ......... Ngày: .................
Chữ ký Giảng viên / Điểm nghiệm thu: ...................................................
========================================================================================
```

#### a. Phần Chuẩn bị (Pre-lab)
1. **Kiểm kê Transistor tự đếm:**
   - `logic_unit_4b`: ........ T | `mux4_4b`: ........ T | `dff_reg4`: ........ T | `flag_unit`: ........ T.
   - Khối cộng 4-bit (RCA / CLA): ........ T $\implies$ **Tổng toàn chip `alu_4b_reg` = ............ T**.
   - **Tổng lát cắt 1-bit `alu_1b_slice` = ............ T**.
2. **Ngân sách thời gian dự kiến:** $T_{clk,min} =$ ............ ps $\implies f_{max} =$ ............ GHz.

#### b. Kết quả Đo đạc Thực hành (In-lab)
1. **Kiểm chứng chuỗi 6 lệnh ALU ($200\,\text{MHz}, T = 5\,\text{ns}$):**

| Chu kỳ | Lệnh | $A[3:0], B[3:0], C_{in}$ | Dự đoán ($OUT, C_{out}, Z$) | Đo LTspice ($OUT, C_{out}, Z$) | Đạt? |
| :-: | :---: | :---: | :---: | :---: | :-: |
| 1 | ADD | `0101, 0011, 0` | ...... , .. , .. | ...... , .. , .. | ..... |
| 2 | ADD tràn | `1100, 0100, 0` | ...... , .. , .. | ...... , .. , .. | ..... |
| 3 | ADD ($C_{in}=1$) | `0111, 1000, 1` | ...... , .. , .. | ...... , .. , .. | ..... |
| 4 | AND | `1010, 1100, 0` | ...... , .. , .. | ...... , .. , .. | ..... |
| 5 | OR | `1010, 0101, 0` | ...... , .. , .. | ...... , .. , .. | ..... |
| 6 | XOR | `1001, 1001, 0` | ...... , .. , .. | ...... , .. , .. | ..... |

2. **Tổng hợp Hiệu năng & Đánh giá PEX (`alu_1b_slice` và `alu_4b_reg`):**

| Thông số kỹ thuật | Dự đoán Pre-lab | Đo Pre-layout | Đo Post-layout PEX (lát cắt 1-bit) | Đánh giá mục tiêu |
| :--- | :---: | :---: | :---: | :---: |
| Trễ thanh ghi ($t_{c-q} + t_{setup}$) | .............. ps | .............. ps | .............. ps | |
| Trễ đường tổ hợp tới hạn ($t_{comb}$) | .............. ps | .............. ps | .............. ps | |
| Chu kỳ tối thiểu ($T_{clk,min}$) | .............. ps | .............. ps | .............. ps | |
| Tần số cực đại ($f_{max}$) | .............. GHz | .............. GHz | .............. GHz | Mục tiêu $\ge 1,0\,\text{GHz}$ |
| Đỉnh dòng $I_{peak}$ & $\Delta V_{IR}$ ước lượng | — | $I_{peak}=$ ...... mA | $\Delta V_{IR} \approx$ ...... mV | Nêu rõ $R_{eff}$ giả định |

3. **Xác thực Layout lát cắt 1-bit `alu_1b_slice{lay}`:**
   - DRC: `....................` | NCC LVS: `....................` | Kích thước ($W \times H$): ......... $\times$ ......... $\mu\text{m}$.

---

## 8. BẢNG KIỂM CHỨNG VÀ ĐỐI CHUẨN KỸ THUẬT (BENCHMARK)

| Thông số kiểm chứng | Dải giá trị kỳ vọng (MOSIS C5N) | Điều kiện kiểm tra |
| :--- | :---: | :--- |
| **Tổng số Transistor** | Toàn chip: **$404\text{T}$** (RCA) / **$456\text{T}$** (CLA, `8T` XOR); Lát cắt 1-bit: **$88\text{T}$** | Khớp cấu trúc các bài 1–9 |
| **Chuỗi 6 lệnh kiểm thử** | Đúng 6/6 chu kỳ cho `OUT[3:0]`, `cout_flag`, `z_flag` | Lấy mẫu sau cạnh lên `clk` |
| **Tần số cực đại $f_{max}$** | Kiểm chứng thực nghiệm qua `.step param Tclk` | Mục tiêu tham chiếu $\ge 1,0\,\text{GHz}$ |
| **Layout `alu_1b_slice`** | 0 errors DRC, NCC `MATCH` | Đủ cả FA, Logic, MUX4, DFF |

---

## 9. HƯỚNG DẪN TỰ CHẨN ĐOÁN LỖI THƯỜNG GẶP

| Hiện tượng lỗi | Nguyên nhân gốc rễ | Cách khắc phục nhanh |
| :--- | :--- | :--- |
| **Cờ `z_flag` luôn bị trễ 1 chu kỳ xung nhịp so với `out[3:0]`** | Đấu ngõ vào của `NOR4` vào ngõ ra `out[3:0]` (sau `dff_reg4`) thay vì đấu vào `res[3:0]` (trước thanh ghi). | Sửa dây `NOR4` lấy tín hiệu từ `res[3:0]` (ngõ ra `mux4_4b`) trước khi vào `DFF_Z`. |
| **Chuỗi lệnh đầu tiên bị sai hoặc `z_flag` treo `X` lúc khởi động** | Quên khởi tạo `.ic` cho các nút lưu trữ của `dff_ms_x1` ở $t=0$. | Thêm `.ic` cho các nút ngõ ra thanh ghi về `0` trước sườn `clk` đầu tiên. |
| **Quét `Tclk` giảm xuống nhỏ hơn $T_{clk,min}$ thấy dữ liệu bị sai lệch ngẫu nhiên** | Vi phạm thời gian thiết lập $t_{setup}$ trên đường tới hạn. | Ghi nhận chu kỳ nhỏ nhất trước khi xảy ra lỗi để tính $f_{max}$. |

---

## 10. RUBRIC ĐÁNH GIÁ NGHIỆM THU CAPSTONE (THANG ĐIỂM 10)

| Tiêu chí đánh giá | Trọng số | Xuất sắc (8.5 – 10) | Khá (7.0 – 8.4) | Đạt (5.0 – 6.9) | Không đạt (< 5.0) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **1. Chuẩn bị Pre-lab & Kiểm kê T** | **15%** | Tự đếm đúng toàn chip ($404\text{T}$/$456\text{T}$) và lát cắt ($88\text{T}$), tính đúng 6 lệnh test và ngân sách thời gian từ số đo Bài 4–6. | Đếm đúng transistor và 6 lệnh test, còn sai sót nhỏ ở ngân sách thời gian. | Đếm sai số T của `mux4_tg`/`dff`/`flag` hoặc thiếu lệnh $C_{in}=1$. | Không làm Pre-lab. |
| **2. Schematic `alu_4b_reg` & Mô phỏng 6 lệnh (Ex10.1–10.5a)** | **25%** | Tích hợp đủ các khối đạt 0 lỗi `F5`; chạy đúng 6/6 lệnh bao gồm cờ `Z, Cout` đồng bộ cùng chu kỳ. | Tích hợp đúng schematic, chạy đúng 5/6 lệnh hoặc cờ `Z` trễ 1 nhịp. | Đấu nhầm bus hoặc thiếu khởi tạo `.ic` làm sai chu kỳ đầu. | Không hoàn thành schematic hoặc sai chức năng. |
| **3. Quét `Tclk` & Phân tích Timing Closure (Ex10.5b)** | **20%** | Quét `.step param Tclk` chuẩn xác, xác định đúng $T_{clk,min}$ và giải thích rõ đường tới hạn qua `NOR4`. | Xác định được $T_{clk,min}$ nhưng giải thích ngân sách thời gian chưa đầy đủ. | Chỉ chạy ở một tần số cố định, chưa quét tìm giới hạn $f_{max}$. | Không thực hiện quét tần số. |
| **4. Layout Lát cắt 1-bit, DRC & NCC (Ex10.6)** | **25%** | Layout `alu_1b_slice{lay}` gọn gàng theo luồng dữ liệu, **0 lỗi DRC**, NCC **MATCH** độc lập. | Đạt **0 lỗi DRC** và NCC **MATCH**, đi dây còn rườm rà. | Còn $\le 2$ lỗi DRC nhỏ hoặc phải sửa dây mới đạt MATCH. | Không hoàn thành layout lát cắt hoặc NCC MISMATCH. |
| **5. PEX, $IR\text{-drop}$ & Bảo vệ đồ án (Ex10.7)** | **15%** | Trích xuất PEX lát cắt thành công, tính đúng $f_{max,pex}$, ước lượng $IR\text{-drop}$ có nêu rõ giả định $R_{eff}$ và bảo vệ tốt. | Trích xuất được PEX và tính $f_{max,pex}$, phần $IR\text{-drop}$ còn sơ sài. | Chỉ hoàn thành PEX một phần hoặc trả lời vấn đáp chưa chắc chắn. | Không làm PEX hoặc không bảo vệ được đồ án. |

---

## 11. TÀI LIỆU THAM KHẢO

1. N. H. E. Weste & D. M. Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*, 4th Ed., Addison-Wesley (Chương 11 & 13: Datapath, Design Methodology & Packaging/Power).
2. J. M. Rabaey, A. Chandrakasan & B. Nikolic, *Digital Integrated Circuits: A Design Perspective*, 2nd Ed., Prentice Hall (Chương 10 & 11: Timing & Arithmetic).
3. R. Jacob Baker, *CMOS: Circuit Design, Layout, and Simulation*, 3rd Ed., Wiley-IEEE Press.
4. Thư viện mô hình SPICE chuẩn phòng thí nghiệm: `C5_models.txt` (sao chép vào thư mục làm việc).
