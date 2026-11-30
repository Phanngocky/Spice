# GIÁO TRÌNH NỘI BỘ DÀNH CHO GIẢNG VIÊN VÀ TRỢ GIẢNG
# BÀI LAB 10 — TEACHER'S BOOK: CAPSTONE 4-BIT REGISTERED ALU & LÁT CẮT 1-BIT
*(Tài liệu chuyên môn lưu hành nội bộ — Tuyệt đối không phát cho sinh viên)*

> **Đi kèm Handout thực hành của sinh viên:** [lab-10-capstone-tich-hop-vi-mach-alu-4bit.md](../02%20-%20Student%20Workbook/lab-10-capstone-tich-hop-vi-mach-alu-4bit.md)  
> **Thư mục giải pháp & Netlist tham chiếu:** [03 - Instructor_Solutions/lab10/](../03%20-%20Instructor_Solutions/lab10/)  
> **Script kiểm chứng số liệu:** [verify_lab10_new.py](../scripts/verify_lab10_new.py)  
> **Tiến trình công nghệ áp dụng:** MOSIS SCMOS C5N 0,5 µm ($V_{DD} = 5,0\,\text{V}, \lambda = 0,30\,\mu\text{m}, L_{min} = 0,60\,\mu\text{m}$).

---

## PHẦN I: KIẾN THỨC NỀN TẢNG, PHÂN TÍCH VẬT LÝ & ĐỊNH CỠ CHUYÊN SÂU

### 10.0 Khái niệm chung, Định nghĩa chuẩn & Vai trò các tầng/tham số trong thực tế
*(Phần trình bày nhanh trên bảng 5–7 phút trước khi vào bài)*

1. **Khái niệm chung:**
   - **Hệ thống Datapath đồng bộ (Registered ALU):** Kết hợp khối tính toán tổ hợp (`Adder` + `Logic` + `MUX4`) nằm trước tầng thanh ghi chốt theo xung nhịp (`DFF`), cho phép ngăn chặn lan truyền xung kim (glitch), đồng bộ dữ liệu theo chu kỳ $T_{clk}$ và đảm bảo cờ `Z`, `C_out` khớp cùng chu kỳ với `OUT[3:0]`.
   - **Phạm vi thực hành Capstone:** Schematic & mô phỏng cấp chip (`alu_4b_reg`), kết hợp **Mask Layout + LVS + PEX đầy đủ cho một lát cắt 1-bit (`alu_1b_slice`)** trong 2 buổi (2 $\times$ 135 phút).
2. **Định nghĩa chuẩn:**
   - **Ngân sách thời gian (Timing Budget):** $T_{clk,min} = t_{c-q} + t_{adder} + t_{MUX4} + t_{NOR4} + t_{setup} + t_{skew}$, với giả định ngõ vào `A, B, OP` đến từ thanh ghi đồng bộ bên ngoài có cùng `dff_ms_x1`.
   - **Sụt áp nguồn ($IR\text{-drop}$):** $\Delta V_{IR} \approx R_{eff} \cdot I_{peak}$, đánh giá qua điện trở vòng/thanh nguồn kim loại nhân với đỉnh dòng `I(Vdd)` đo trong SPICE (nguồn áp lý tưởng luôn cho $0\,\text{mV}$).
3. **Vai trò từng tầng mạch & tham số trong thực tế:**

| Tầng / Tham số | Vai trò trong mạch & Ý nghĩa thực tế khi thiết kế chip |
| :--- | :--- |
| **Khối Cộng (`rca_4b` mặc định / `cla_adder_4b` tùy chọn)** | Quyết định đường trễ tổ hợp dài nhất $t_{comb,max}$ trong lệnh `ADD`. Mặc định dùng `full_adder_1b` (Bài 6, bắt buộc) để sinh viên không phụ thuộc vào Bài 9 (tự chọn). |
| **Khối Logic (`AND, OR, XOR`) & `mux4_4b`** | Thực hiện song song các phép toán bit; `mux4_tg` ($18\text{T}$/bit) chọn kết quả đưa ra bus `res[3:0]`. |
| **Khối Cờ (`NOR4` + 2 `DFF`)** | `NOR4` lấy trực tiếp từ `res[3:0]` **trước** thanh ghi, giúp `z_flag` và `cout_flag` chốt đồng thời với `OUT[3:0]` tại cùng sườn lên `CLK` (nhưng cộng thêm trễ $t_{NOR4}$ vào đường tới hạn). |
| **Thanh ghi ngõ ra `dff_reg4` (`dff_ms_x1`)** | Quyết định $t_{c-q}$ ($\approx 144\,\text{ps}$) và $t_{setup}$ ($\approx 76\,\text{ps}$), là hai thành phần cố định chiếm phần lớn ngân sách thời gian. |

---

### 10.1 Đính chính Kiểm kê Transistor toàn chip (Không phải `358 T`!)

Theo kết quả đối chiếu từ `verify_lab10_new.py` khớp 100% với các bài 1–9:

| Khối chức năng | Chi tiết cấu thành | Số T (chuẩn) | Handout cũ ghi nhầm |
| :--- | :--- | :---: | :---: |
| **Khối Cộng 4-bit** | Mặc định RCA (`4 x 28T` Mirror Adder) / Tùy chọn CLA (`164T` với `8T` XOR) | **$112\text{T}$** / $164\text{T}$ | $134\text{T}$ |
| **Khối Logic 4-bit** | `4 x AND (6T)` + `4 x OR (6T)` + `4 x XOR (8T hoặc 6T)` | **$80\text{T}$** (hoặc $72\text{T}$) | $72\text{T}$ |
| **Khối `mux4_4b`** | `4 x mux4_tg` (`18T` từ Bài 4) | **$72\text{T}$** | $64\text{T}$ |
| **Thanh ghi `dff_reg4`** | `4 x dff_ms_x1` (`22T` từ Bài 5) | **$88\text{T}$** | $72\text{T}$ |
| **Khối Cờ (`flag_unit`)** | `NOR4` (`8T`) + `DFF_Z` (`22T`) + `DFF_Cout` (`22T`) | **$52\text{T}$** | $16\text{T}$ |
| **TỔNG TOÀN CHIP** | **Mặc định RCA: $404\text{T}$** / **Tùy chọn CLA (`8T` XOR): $456\text{T}$** | **$404\text{T} / 456\text{T}$** | $358\text{T}$ |
| **Lát cắt 1-bit (`alu_1b_slice`)** | `1 FA (28T) + 1 Logic (20T) + 1 MUX4 (18T) + 1 DFF (22T)` | **$88\text{T}$** | — |

---

### 10.2 Ngân sách Thời gian & Tính khả thi của Mốc $f_{max} \ge 1,0\,\text{GHz}$

Sử dụng số liệu suy dẫn đã kiểm chứng từ Bài 4, Bài 5, Bài 6, Bài 9 (Pre-layout):
- $t_{c-q} \approx 144\,\text{ps}$, $t_{setup} \approx 76\,\text{ps}$ (Bài 5), $t_{MUX4} \approx 95\,\text{ps}$ (Bài 4), $t_{NOR4} \approx 55\,\text{ps}$, $t_{skew} = 40\,\text{ps}$.
- **Phương án mặc định RCA 4-bit ($t_{RCA} \approx 240\,\text{ps}$):** $T_{clk,min} \approx 650\,\text{ps} \implies f_{max,pre} \approx 1,54\,\text{GHz}$.
- **Phương án CLA 4-bit ($t_{CLA} \approx 150\,\text{ps}$):** $T_{clk,min} \approx 560\,\text{ps} \implies f_{max,pre} \approx 1,79\,\text{GHz}$.
- **Lưu ý sư phạm:** Sau trích xuất ký sinh PEX, độ trễ thường tăng 30–50%, đẩy $T_{clk,min}$ lên gần ngưỡng $0,85 - 1,0\,\text{ns}$. Vì vậy $f_{max} \ge 1,0\,\text{GHz}$ phải được trình bày như **mục tiêu cần kiểm chứng** chứ không khẳng định chắc chắn trước khi chạy SPICE!

---

## PHẦN II: KỊCH BẢN GIẢNG DẠY, ĐÁP ÁN CHI TIẾT & SỐ LIỆU ĐỐI CHUẨN

### 10.3 Kế hoạch Giảng dạy 2 Buổi ($2 \times 135$ Phút)
- **Buổi 1 (Schematic & Mô phỏng SPICE cấp chip):**
  * 10': Cổng kiểm tra Pre-lab (đếm $404\text{T}/456\text{T}$, 6 lệnh test, công thức $T_{clk,min}$).
  * 45' (Ex10.1–10.3) + 25' (Ex10.4): Dựng phân cấp và tích hợp `alu_4b_reg{sch}`. Kiểm tra kỹ xem sinh viên có nối `NOR4` vào `res[3:0]` **trước** thanh ghi hay không.
  * 45' (Ex10.5) + 10': Sinh viên chạy testbench 6 lệnh ($200\,\text{MHz}, T=5\,\text{ns}$) với `.ic` và quét `.step param Tclk` tìm $f_{max,pre}$.
- **Buổi 2 (Layout Lát cắt 1-bit, LVS & PEX):**
  * 75' (Ex10.6): Layout `alu_1b_slice{lay}` ($88\text{T}$) dùng khung ray nguồn chuẩn, chạy DRC (0 lỗi) và NCC (`MATCH`).
  * 45' (Ex10.7) + 15': Trích xuất PEX lát cắt, chạy đo $f_{max,pex}$, ước lượng $IR\text{-drop}$ ($R_{eff} \cdot I_{peak}$) và nghiệm thu.

---

### 10.4 Đáp án Chi tiết Pre-lab

1. **Đếm Transistor:** Toàn chip = **$404\text{T}$** (RCA) hoặc **$456\text{T}$** (CLA, `8T` XOR); Lát cắt 1-bit = **$88\text{T}$**.
2. **Đáp án 6 lệnh kiểm thử ALU:**
   - Lệnh 1 (`ADD 5+3+0`): `OUT = 1000` ($8$), `Cout = 0`, `Z = 0`
   - Lệnh 2 (`ADD 12+4+0`): `OUT = 0000` ($0$), `Cout = 1`, `Z = 1`
   - Lệnh 3 (`ADD 7+8+1`): `OUT = 0000` ($0$), `Cout = 1`, `Z = 1`
   - Lệnh 4 (`AND 10&12`): `OUT = 1000` ($8$), `Cout = 0`, `Z = 0`
   - Lệnh 5 (`OR 10|5`): `OUT = 1111` ($15$), `Cout = 0`, `Z = 0`
   - Lệnh 6 (`XOR 9^9`): `OUT = 0000` ($0$), `Cout = 0`, `Z = 1`

---

### 10.5 Kịch bản Gỡ lỗi Socratic cho Giảng viên

1. **Sinh viên báo: *"Thầy ơi, ở Lệnh 2 (`12+4`), `OUT[3:0]` bằng `0000` ở chu kỳ 2, nhưng cờ `z_flag` của em mãi đến chu kỳ 3 mới lên 1!"***
   - *Gợi ý Socratic:* "Em kiểm tra lại xem 4 chân ngõ vào của cổng `NOR4` trong `flag_unit` đang lấy từ bus `res[3:0]` (trước thanh ghi) hay đang lấy từ `out[3:0]` (sau thanh ghi `dff_reg4`)?" $\implies$ Sinh viên tự sửa lại nối vào `res[3:0]`.
2. **Sinh viên thắc mắc: *"Trong LTspice em đo độ sụt áp trên dây `vdd` tại cổng con ra đúng `0.000 mV`!"***
   - *Gợi ý Socratic:* "Nguồn `Vdd` và dây nối trong sơ đồ nguyên lý (hoặc PEX chỉ có tụ ký sinh mà không có điện trở dây) có điện trở `R` bằng mấy? Muốn tính $IR\text{-drop}$ thực tế từ đỉnh dòng `I_peak(Vdd)`, em cần nhân với đại lượng gì của đường kim loại?" $\implies$ Sinh viên hiểu cách dùng mô hình $R_{eff} \cdot I_{peak}$.

---

## PHẦN III: TIÊU CHÍ NGHIỆM THU & BỘ CÂU HỎI VẤN ĐÁP BẢO VỆ

### 10.6 Barem chấm điểm tổng hợp (Thang 10)
- **Pre-lab (1,5 điểm):** Tự đếm đúng $404\text{T}/456\text{T}$ và $88\text{T}$, đúng 6 lệnh, tính đúng ngân sách thời gian.
- **Schematic & 6 lệnh (2,5 điểm):** `alu_4b_reg{sch}` 0 lỗi `F5`, chạy đúng 6/6 lệnh kể cả cờ `Z, Cout`.
- **Timing Closure (2,0 điểm):** Quét `.step param Tclk` đúng phương pháp và xác định đúng $T_{clk,min}$.
- **Layout lát cắt 1-bit (2,5 điểm):** `alu_1b_slice{lay}` đạt 0 lỗi DRC và NCC `MATCH`.
- **PEX, $IR\text{-drop}$ & Bảo vệ (1,5 điểm):** Có số liệu PEX, ước lượng $IR\text{-drop}$ kèm giả định $R_{eff}$ và trả lời tốt vấn đáp.

### 10.7 Bộ câu hỏi bảo vệ miệng chọn lọc (3 câu)
1. *"Tại sao trong phép tính $T_{clk,min}$ của ALU ta phải cộng thêm cả độ trễ của cổng `NOR4` vào đường tới hạn `ADD`?"* (Đáp: Vì cờ `z_flag` cũng phải được chốt đồng bộ tại cùng sườn lên `CLK` như `OUT[3:0]`, nên tín hiệu `res[3:0]` sau bộ cộng + MUX4 phải đi qua thêm `NOR4` trước khi kịp thời gian thiết lập $t_{setup}$ của `DFF_Z`).
2. *"Nếu trong bộ cộng của ALU ta thay thế `rca_4b` bằng `cla_adder_4b`, thì đường tới hạn thay đổi ra sao và có chắc chắn đạt $f_{max} \ge 1,0\,\text{GHz}$ sau PEX không?"* (Đáp: Giảm được khoảng $80-100\,\text{ps}$ ở tầng cộng Pre-layout, nhưng sau PEX tụ ký sinh tăng 30–50%, cần chạy kiểm chứng SPICE thực tế trên từng thiết kế).
3. *"Tại sao trong môn học này ta thực hiện Layout và LVS/PEX đầy đủ cho lát cắt 1-bit `alu_1b_slice` thay vì vẽ phẳng cả 404–456 transistor trong một buổi?"* (Đáp: Lát cắt 1-bit chứa đầy đủ các thành phần đại diện từ FA, Logic, MUX4 đến DFF, phản ánh trung thực ký sinh đường dữ liệu và vừa vặn quỹ thời gian để phân tích sâu LVS và PEX).
