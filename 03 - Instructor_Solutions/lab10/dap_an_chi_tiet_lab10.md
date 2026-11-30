# ĐÁP ÁN CHI TIẾT & HƯỚNG DẪN NGHIỆM THU — LAB 10 (CAPSTONE ALU 4-BIT)

> **Tệp đồng bộ:** Đã đồng bộ 100% với [lab-10-capstone-tich-hop-vi-mach-alu-4bit.md](../../02%20-%20Student%20Workbook/lab-10-capstone-tich-hop-vi-mach-alu-4bit.md), [Lab10_Teacher_Book.md](../../Teacher_Book/Lab10_Teacher_Book.md) và `scripts/verify_lab10_new.py`.  
> **Tiến trình PDK:** ON Semiconductor C5N $0{,}5\,\mu\text{m}$ ($\lambda = 0{,}3\,\mu\text{m}$, $V_{DD} = 5{,}0\,\text{V}$).

---

## 1. Đáp án Pre-Lab & Kiểm đếm Transistor (404 T / 456 T / 88 T)

### Câu 1 — Bảng kiểm đếm Transistor toàn hệ thống

#### A. Cấu hình Baseline (RCA 4-bit — Khuyên dùng cho thiết kế đồng bộ)
| Khối chức năng | Số bit / Thành phần | Công thức đếm | Tổng số T |
| :--- | :--- | :--- | :---: |
| **Bộ cộng RCA 4-bit** | 4 × Mirror Full Adder (Lab 6) | $4 \times 28\,\text{T}$ | **112 T** |
| **Khối Logic Unit 4-bit** | 4 lát cắt (`NAND2+INV`, `NOR2+INV`, `XOR2`) | $4 \times (6 + 6 + 8)\,\text{T}$ | **80 T** |
| **MUX 4:1 (4-bit)** | 4 × (2 TG mức 1 + 1 TG mức 2 + 6 INV chung) | $4 \times 18\,\text{T}$ | **72 T** |
| **Thanh ghi ngõ ra (`dff_reg4`)** | 4 × `dff_ms_x1` (Lab 5) | $4 \times 22\,\text{T}$ | **88 T** |
| **Khối cờ (`flag_unit`)** | 1 × `NOR4` (8T) + `DFF_Z` (22T) + `DFF_Cout` (22T) | $8 + 22 + 22\,\text{T}$ | **52 T** |
| **TỔNG TOÀN CHIP (RCA)** | — | $112 + 80 + 72 + 88 + 52$ | **404 T** |

> *Ghi chú biến thể:*
> - Nếu dùng **CLA 4-bit** (tùy chọn từ Lab 9 thay cho RCA 112 T): $164\,\text{T}$ (tổng chip **456 T** với XOR 8T, hoặc **432 T** nếu thay XOR 8T bằng XOR 6T).
> - Nếu thiết kế **1-bit slice (`alu_1b_slice`)** để vẽ layout: $1\text{ FA }(28\text{T}) + 1\text{ Logic }(20\text{T}) + 1\text{ MUX4 }(18\text{T}) + \text{phần DFF/đệm }(22\text{T}) = \mathbf{88\,\text{T}}$.

### Câu 2 — Bảng chân trị 6 vector kiểm thử bắt buộc
| STT | `OP[1:0]` | Phép toán | `A[3:0]` | `B[3:0]` | `C_in` | `OUT[3:0]` | `C_out` | `Z` | Ý nghĩa kiểm chứng |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | `00` | `ADD` | `1111` (15) | `0000` (0) | `1` | `0000` (0) | **`1`** | **`1`** | Đường gợn sóng Carry xấu nhất (`C0` lan tới `C4`) + bật cả `C_out` và `Z`. |
| **2** | `00` | `ADD` | `0101` (5) | `0011` (3) | `0` | `1000` (8) | `0` | `0` | Kiểm tra cộng có nhớ nội (`C1=1, C2=1, C3=1`) không tràn `C_out`. |
| **3** | `01` | `AND` | `1010` (10) | `0101` (5) | `1` | `0000` (0) | **`0`** | **`1`** | Kiểm tra phép AND ra 0 bật cờ `Z=1`; ép `C_out = 0` dù `C_in = 1`. |
| **4** | `01` | `AND` | `1100` (12) | `1010` (10) | `0` | `1000` (8) | `0` | `0` | Xác nhận từng bit AND hoạt động độc lập. |
| **5** | `10` | `OR` | `1010` (10) | `0101` (5) | `0` | `1111` (15) | `0` | `0` | Kiểm tra phép OR tạo tất cả các bit bằng 1 (`Z = 0`). |
| **6** | `11` | `XOR` | `1010` (10) | `1010` (10) | `1` | `0000` (0) | **`0`** | **`1`** | Kiểm tra `A == B` cho `OUT = 0000`, bật cờ `Z = 1`, ép `C_out = 0`. |

*(Lưu ý quan trọng: Hai cờ `C_out` và `Z` được trích xuất **tổ hợp trước thanh ghi ngõ ra** để phản ánh ngay trạng thái trong chu kỳ tính toán, không bị trễ thêm 1 chu kỳ xung nhịp).*

---

## 2. Ngân sách Thời gian (Timing Budget) & Công thức $f_{max}$

Đường tới hạn (Critical Path) ở phép toán `ADD` (`A[0], B[0], C_in -> C4/Sum[3] -> MUX 4:1 -> DFF ngõ ra`):

$$T_{clk,\min} = t_{c\text{-}q} + t_{\text{Adder}} + t_{\text{MUX4}} + t_{\text{setup}} + t_{\text{skew}}$$

| Thành phần | Giá trị Pre-layout (Baseline RCA) | Giá trị Pre-layout (Optional CLA) | Nguồn gốc tham chiếu |
| :--- | :---: | :---: | :--- |
| $t_{c\text{-}q}$ (DFF) | $144\,\text{ps}$ | $144\,\text{ps}$ | Kết quả hiệu chỉnh Lab 5 |
| $t_{\text{Adder}}$ | $295\,\text{ps}$ (RCA 4-bit) | $205\,\text{ps}$ (CLA 4-bit) | Lab 6 / Lab 9 |
| $t_{\text{MUX4}}$ | $95\,\text{ps}$ | $95\,\text{ps}$ | Lab 4 (2 tầng TG) |
| $t_{\text{setup}}$ | $76\,\text{ps}$ | $76\,\text{ps}$ | Kết quả hiệu chỉnh Lab 5 |
| $t_{\text{skew}}$ | $40\,\text{ps}$ | $40\,\text{ps}$ | Ngân sách lệch pha cây clock |
| **$T_{clk,\min}$ (Pre-layout)** | **$650\,\text{ps}$** | **$560\,\text{ps}$** | Tổng các thành phần |
| **$f_{\max}$ (Pre-layout)** | **$1{,}54\,\text{GHz}$** | **$1{,}79\,\text{GHz}$** | $1 / T_{clk,\min}$ |

> **Định hướng nghiệm thu Post-PEX:** Khi trích xuất điện dung/điện trở ký sinh (PEX) trên lát cắt `alu_1b_slice` và mở rộng cho 4 bit, trễ thường tăng 30–50%. Mục tiêu $f_{\max} \ge 1{,}0\,\text{GHz}$ là **chỉ tiêu cần đo kiểm chứng trên SPICE**, không mặc định đạt sẵn nếu dây nối dài. Sinh viên cần báo cáo rõ $f_{\max,\text{pre}}$ và $f_{\max,\text{PEX}}$, và dùng xung nhịp kiểm thử chức năng chuẩn ở $f_{clk} = 200\,\text{MHz}$ ($T = 5\,\text{ns}$) trước khi quét tìm $f_{\max}$.

---

## 3. Phân tích Sụt áp Nguồn ($IR\text{-drop}$)

Phương pháp đo chuẩn trong LTspice:
1. Chèn một điện trở nối tiếp mô phỏng trở kháng đường nguồn $R_{\text{eff}}$ (ví dụ $R_{\text{eff}} = 5\text{–}20\,\Omega$ tùy chiều dài/độ rộng kim loại Metal1/Metal2) giữa nguồn $V_{DD} = 5{,}0\,\text{V}$ và nút `VDD_CHIP`.
2. Đo dòng đỉnh tức thời $I_{\text{peak}}(V_{DD})$ tại thời điểm xung nhịp kích hoạt đồng loạt (`CLK` lên cạnh, `1111 + 0000 + 1`).
3. Tính độ sụt áp tĩnh/đỉnh:
   $$\Delta V_{IR} = R_{\text{eff}} \cdot I_{\text{peak}}(V_{DD})$$
   Với $I_{\text{peak}} \approx 10\text{–}20\,\text{mA}$ và $R_{\text{eff}} \approx 3\text{–}10\,\Omega$, độ sụt áp vào khoảng $30\text{–}200\,\text{mV}$ (an toàn dưới ngưỡng 10% của $5{,}0\,\text{V}$ tức $500\,\text{mV}$). Nếu dùng dây nguồn quá mảnh ($R_{\text{eff}} > 50\,\Omega$), $\Delta V_{IR}$ vượt ngưỡng an toàn và làm tăng trễ đường tới hạn.

---

## 4. Phạm vi Layout & Tiêu chí Chấm điểm (2 buổi × 135 phút)

- **Buổi 1 (135'):** Hoàn thiện netlist/schematic 4-bit (`Baseline RCA 404 T` hoặc `Optional CLA 456 T`), mô phỏng đủ 6 vector ở $200\,\text{MHz}$ ($T = 5\,\text{ns}$), đo $t_{pd}$ đường tới hạn, tính $f_{\max,\text{pre}}$ và đo $IR\text{-drop}$.
- **Buổi 2 (135'):** Thiết kế layout 1 lát cắt **1-bit slice (`alu_1b_slice`, ~88 T)** trong Electric VLSI (chuẩn chiều cao hàng cell đồng nhất, thanh nguồn VDD/GND rộng $\ge 6\lambda$), chạy **DRC = 0 lỗi**, **LVS = Match 100%**, trích xuất **PEX** và mô phỏng lại để so sánh $t_{pd,\text{PEX}}$ với $t_{pd,\text{pre}}$.
