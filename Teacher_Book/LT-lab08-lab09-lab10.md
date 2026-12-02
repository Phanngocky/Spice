# LÝ THUYẾT DÀNH CHO GIẢNG VIÊN — LAB 8, LAB 9 VÀ LAB 10

> **Nhãn số liệu:** **`[PDK]`** trích từ [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt); **`[suy dẫn]`** tính tay/đếm/ước lượng theo mô hình bậc hai; **`[K]`** cần giảng viên xác nhận bằng chạy thực tế trên LTspice/Electric.  
> **Tham số chuẩn (`[PDK]`/`[suy dẫn]`):** $V_{DD} = 5{,}0\,\text{V}$; $V_{tn0} = 0{,}70\,\text{V}$; $\lvert V_{tp0} \rvert = 0{,}80\,\text{V}$; $K'_n = 120\,\mu\text{A/V}^2$; $K'_p = 40\,\mu\text{A/V}^2$; $\gamma_n = 0{,}40\,\text{V}^{1/2}$; $\gamma_p = 0{,}50\,\text{V}^{1/2}$; $2\phi_F = 0{,}70\,\text{V}$ (đã thống nhất với Lab 4); $R_{on,n0} \approx 969\,\Omega$; $R_{on,p0} \approx 992\,\Omega$.

---

# CHƯƠNG 8. Ô NHỚ SRAM 6T VÀ MẠCH KHUẾCH ĐẠI CẢM NHẬN

## 8.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) giải thích 3 chế độ Hold/Read/Write của ô 6T; (2) tính $V_Q$ khi đọc, mức $Q$ khi ghi, và hiểu xung đột thiết kế $CR / PR$; (3) vẽ Butterfly Curve và xác định $SNM$ bằng xoay trục $45^\circ$; (4) hiểu động học bitline ($C_{BL} = 1\,\text{pF}$) và nguyên lý khuếch đại tái tạo của Sense Amplifier (VLSA); (5) lượng hóa lợi ích của đọc có VLSA so với đọc không VLSA.
- **Kiến thức cần có:** Lab 1 (VTC, $V_M$), Lab 5 (bistable), Lab 7 (nút thả nổi).
- **Ghi chú kế hoạch:** Ngoài đề cương / tự chọn hoặc đề tài đồ án; không có layout theo roadmap đề xuất.

## 8.2 Giới thiệu chung

**SRAM 6T** gồm hai inverter ghép vòng (`4 T`: 2 driver NMOS, 2 load PMOS) để lưu một bit, và 2 transistor truy cập NMOS (`access`) nối ô với cặp **bitline** `BL`, `BLB`, điều khiển bởi **wordline** `WL`.
- **Hold (`WL = 0`):** Ô giữ trạng thái ổn định.
- **Read:** `BL, BLB` nạp trước lên $V_{DD}$ rồi thả nổi, bật `WL`; phía lưu `'0'` kéo bitline tương ứng xuống nhẹ; **Sense Amplifier (VLSA)** khuếch đại độ lệch vi sai nhỏ ($\pm 150\,\text{mV}$) thành mức logic đầy đủ.
- **Write:** `BL, BLB` được lái mạnh (một phía `0 V`), bật `WL` để ghi đè trạng thái ô.

## 8.3 Ý nghĩa thực tiễn và ứng dụng

- **Bộ nhớ đệm (Cache), Register File, SRAM nhúng** thường chiếm diện tích lớn nhất trong SoC; ô 6T lặp lại hàng triệu lần nên mọi lựa chọn kích thước đều nhân lên toàn mảng.
- **Thiết kế SRAM là thiết kế biên độ ổn định (margin):** $SNM_{read}$, write margin, $V_{\min}$ và năng suất sản xuất (yield). Sai lệch $V_{th}$ ngẫu nhiên (mismatch) tỉ lệ nghịch với $\sqrt{W \cdot L}$ (định luật Pelgrom).
- **Sense Amplifier** quyết định tốc độ và năng lượng đọc: đọc sớm ở $\Delta V_{BL} = 150\,\text{mV}$ thay vì chờ xả toàn bộ `BL` xuống $V_{DD}/2$ giảm mạnh cả trễ và năng lượng nạp lại bitline.

## 8.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| $CR$ (Cell Ratio) | $(W/L)_{driver} / (W/L)_{access}$ | Quyết định độ ổn định khi đọc |
| $PR$ (Pull-up Ratio) | $(W/L)_{load} / (W/L)_{access}$ | Quyết định khả năng ghi; tính theo $W/L$, chưa kể $K'$ |
| $V_Q$ (Read bump) | Điện áp nút lưu `'0'` dâng lên khi đọc | Phải thấp hơn ngưỡng lật của inverter đối diện |
| $SNM$ | Cạnh hình vuông lớn nhất lọt vào **thùy nhỏ hơn** của Butterfly | $SNM_{hold} > SNM_{read}$ |
| Butterfly Curve | VTC hai inverter vẽ lồng trên cùng đồ thị | Xoay trục $45^\circ$ để đo trên LTspice |
| $C_{BL}$ | Điện dung ký sinh của đường bitline | Cỡ $1\,\text{pF}$ cho cột lớn |
| $\Delta V_{BL}$ | Độ lệch vi sai trên cặp bitline khi đọc | Đầu vào cho VLSA |
| Offset SA | Độ lệch ngưỡng ngẫu nhiên do mismatch | Giới hạn $\Delta V_{BL}$ tối thiểu |

## 8.5 Mô hình và công thức cốt lõi

### A. Hold và $SNM$
Với bộ kích thước chuẩn của bài (**Driver $8\lambda_{DR}/2\lambda_{DR}$, Access $4\lambda_{DR}/2\lambda_{DR}$, Load $2\lambda_{DR}/2\lambda_{DR}$**) và mô hình bậc hai: $V_M(\text{hold}) \approx 1{,}48\,\text{V}$; **$SNM_{hold} \approx 1{,}30\,\text{V}$** (`[suy dẫn]`). Phương pháp đo LTspice: xoay trục $45^\circ$:
$$u = \frac{x - y}{\sqrt{2}}, \qquad v = \frac{x + y}{\sqrt{2}} \implies SNM = \frac{\max \lvert v_1(u) - v_2(u) \rvert}{\sqrt{2}}$$

### B. Đọc và công thức chính xác $V_Q$
Ô lưu $Q = 0$, $BL = V_{DD}$, $WL = V_{DD}$. Access NMOS bão hòa, Driver NMOS ở triode. Đặt $u = V_{DD} - V_{tn0} = 4{,}3\,\text{V}$:
$$\frac{1}{2} K_a (u - V_Q)^2 = K_d \left( u V_Q - \frac{V_Q^2}{2} \right) \implies \mathbf{V_Q = u \left[ 1 - \sqrt{\frac{CR}{1 + CR}} \right]}$$
Với $CR = 2$: $V_Q \approx \mathbf{0{,}79\,\text{V}}$ (bỏ body effect) và $\approx \mathbf{0{,}74\,\text{V}}$ (có body effect $\gamma_n = 0{,}40, 2\phi_F = 0{,}70$ `[PDK]`) `[suy dẫn]`. Công thức xấp xỉ bậc nhất $V_Q \approx u / (2 \cdot CR)$ cho $1{,}075\,\text{V}$ (sai $36$%), chỉ dùng khi $CR \gg 1$.
- **Tiêu chí ổn định:** $V_Q$ phải nhỏ hơn ngưỡng chuyển mạch $V_M$ của inverter đối diện ($V_M \approx 1{,}48\,\text{V}$ khi Hold, dịch lên $\approx 2{,}09\,\text{V}$ khi đọc `[suy dẫn]`). Quy tắc $V_Q < V_{tn}$ chỉ là quy tắc bảo thủ.
- **$SNM_{read}$:** giảm xuống $\approx \mathbf{0{,}30\text{–}0{,}34\,\text{V}}$ (`[suy dẫn; K]`).

### C. Ghi và xung đột $CR / PR$
Khi ghi `'0'` ($BL=0, WL=V_{DD}$): tuy $PR = 0{,}5$, do $K'_n / K'_p = 3$ nên tỉ số sức kéo Access/Load $= (120\cdot 2)/(40\cdot 1) = \mathbf{6}$, kéo $Q$ xuống $\approx \mathbf{0{,}36\,\text{V}} \ll V_M \approx 1{,}48\,\text{V}$ (`[suy dẫn]`). *Lưu ý:* $W_L = 2\lambda_{DR}$ chỉ dùng mô phỏng SPICE (layout phải $W_L \ge 3\lambda_{DR}$ `[K]`).

### D. Động học xả Bitline (`Ex8.2` Ca B)
Với $C_{BL} = 1\,\text{pF}$ và dòng ô $I_{cell} \approx 1{,}4\text{–}1{,}5\,\text{mA}$ (`[suy dẫn]`):
$$t = \frac{C_{BL} \cdot \Delta V_{BL}}{I_{cell}} \implies \Delta V_{BL} = 150\,\text{mV} \text{ đạt sau } \mathbf{\approx 0{,}10\text{–}0{,}11\,\text{ns}}$$
Ở $t = 2\,\text{ns}$ ($12\text{n}$) bitline đã tụt xuống $\approx 2{,}2\text{–}2{,}4\,\text{V}$, không còn ở vùng $150\,\text{mV}$; vì vậy trong `Ex8.2` đo $\Delta V_{BL}$ tại **`10.1n` và `10.3n`** cùng thời điểm $t_{150\text{mV}}$. Xả tới $V_{DD}/2 = 2{,}5\,\text{V}$ mất $\approx 1{,}8\text{–}1{,}9\,\text{ns}$ (`[suy dẫn]`).

### E. Sense Amplifier (`VLSA`, `Ex8.3`–`Ex8.4`)
- Thời gian chốt tái tạo: $t_{latch} \approx \tau \ln(\Delta V_{out}/\Delta V_{in})$ với $\tau = C/g_m$ ($\Delta V_{in}=0{,}15\,\text{V}, \Delta V_{out}=4{,}5\,\text{V} \implies t_{latch} \approx 70\text{–}200\,\text{ps}$ `[suy dẫn thô; K]`).
- **Tầng nhập `Mn_pass1/2`:** NMOS pass chỉ truyền tới $V_G - V_{tn}(V_{SB}) \approx 3{,}6\text{–}3{,}8\,\text{V}$, không truyền được mức chung $\approx 5\,\text{V}$ từ `BL/BLB`; phải dùng khóa cách ly điều khiển bởi `saen_b` (ngược pha `saen`) kết hợp cổng truyền CMOS (`tg_gate`) hoặc PMOS pass khi `BL/BLB` ở gần $V_{DD}$.
- **Năng lượng nạp lại bitline:** $\Delta E = C_{BL} V_{DD} \Delta V_{BL}$ $\implies$ đọc ở $0{,}15\,\text{V}$ tiết kiệm $\approx 94$% năng lượng nạp lại bitline so với xả tới $2{,}5\,\text{V}$ (`[suy dẫn]`).

![Sơ đồ nguyên lý ô nhớ SRAM 6T](../02%20-%20Student%20Workbook/images/sram_6t_cell_schematic.png)

![Sơ đồ nguyên lý mạch khuếch đại cảm nhận VLSA](../02%20-%20Student%20Workbook/images/sense_amplifier_schematic.png)

![Butterfly Curve SRAM 6T che do Hold va Read (SNM)](images/lt08_butterfly_snm.png)

![Dien ap V_Q(CR) va thang thoi gian xa Bitline C_BL = 1 pF](images/lt08_sram_butterfly_vlsa.png)

## 8.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| $SNM_{hold}, SNM_{read}$ (`Ex8.1`) | `.dc` VTC + xoay trục $45^\circ$ | $\approx 1{,}30\,\text{V}$ và $0{,}30\,\text{V}$ (`[suy dẫn]`) | Nhầm thùy lớn hơn |
| $V_Q$ khi đọc (`Ex8.2` Ca A) | `BL = BLB = 5V`, `WL = 5V` | $\approx 0{,}74\text{–}0{,}79\,\text{V}$ ($CR = 2$) | Quên `.ic V(q)=0 V(qb)=5.0` |
| $\Delta V_{BL}(t)$ (`Ex8.2` Ca B) | `C_BL = 1 pF` thả nổi, `WL` lên ở `10n` | $150\,\text{mV}$ sau $\approx 0{,}1\,\text{ns}$ | Đo ở `12n/14n` đã tụt sâu khỏi $150\,\text{mV}$ (`10.1n / 10.3n`) |
| $t_{write\_1}, t_{write\_0}$ (`Ex8.2` Ca C) | `.tran`, mốc `2.5V` | $t_{write\_1}$ chậm hơn (qua Load PMOS) | Chưa cô lập nguồn lái `BL` sau Ca B |
| $t_{latch}$ (`Ex8.3`) | `saen` lên `5V`, `saen_b` xuống `0` | $70\text{–}200\,\text{ps}$ (`[suy dẫn; K]`) | Thiếu `saen_b` hoặc NMOS pass nghẽn ở `5V` |
| So sánh có/không VLSA (`Ex8.4`) | `t_with_sa` vs `t_no_sa` ($2{,}5\text{V}$) | Nhanh hơn và tiết kiệm năng lượng rõ rệt | Không thống nhất mốc đo |

## 8.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "$V_Q < V_{tn}$ là điều kiện bắt buộc" | Điều kiện vật lý đúng là $V_Q < V_M$ của inverter đối diện |
| "$PR$ chỉ tính theo $W/L$" | Phải nhân thêm tỉ số $K'_n / K'_p = 3$ |
| "Với $C_{BL}=1\,\text{pF}$, $\Delta V_{BL}=150\,\text{mV}$ đo ở `2–4 ns`" | Ở $1\,\text{pF}$, $150\,\text{mV}$ chỉ mất $\approx 0{,}11\,\text{ns}$ |
| "NMOS pass truyền nguyên vẹn mức `5V` vào `so/sob`" | Bị giới hạn ở $V_G - V_{tn} \approx 3{,}79\,\text{V}$; cần `tg_gate` hoặc PMOS pass |

## 8.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Ô 6T và 3 chế độ (3 phút); (2) $V_Q$ và xung đột $CR / PR$ (3 phút); (3) Thang thời gian bitline và VLSA tái tạo (3 phút); (4) Butterfly Curve và $SNM$ (1 phút).

**Câu hỏi vấn đáp:**
1. *Vì sao đọc làm giảm $SNM$?* — Access NMOS kéo nút `'0'` lên $V_Q$, hai VTC tiến lại gần nhau hơn.
2. *Vì sao $CR$ lớn tốt cho đọc nhưng tốn diện tích?* — Driver NMOS phải rộng hơn.
3. *Ghi thành công khi nào?* — Khi `Q` bị kéo xuống dưới $V_M$ của inverter đối diện.
4. *Vì sao VLSA cần $\Delta V_{BL}$ lớn hơn offset?* — Mismatch $V_{th}$ giữa `Mn1, Mn2` có thể làm chốt sai chiều nếu $\Delta V_{BL} < \Delta V_{os}$.
5. *Vì sao NMOS pass không dùng được ở mức chung gần $V_{DD}$?* — Giới hạn $V_G - V_{tn}(V_{SB})$.

**Tiêu chí đạt:** Tính và đo đúng $V_Q$, mức $Q$ khi ghi; đo $SNM_{hold}/SNM_{read}$ bằng xoay trục $45^\circ$; đo $\Delta V_{BL}(t)$ ở mốc `10.1n/10.3n` + $t_{150\text{mV}}$; đo $t_{latch}$ hai chiều và đối sánh có/không VLSA.

## 8.9 Liên hệ và tài liệu đọc
- Liên hệ Lab 5 (bistable), Lab 7 (nút thả nổi). Tài liệu: Weste & Harris; Rabaey et al. (Memory Design); Seevinck et al. (SNM).

## 8.10 Việc giảng viên phải xác nhận trước buổi dạy
- [x] $\gamma_n = 0{,}40, 2\phi_F = 0{,}70$ thống nhất từ `C5_models.txt` (`[PDK]`, khớp Lab 4).
- [ ] $V_Q$, $SNM_{hold}/SNM_{read}$, $t_{write}$, $t_{150\text{mV}}$ và $t_{latch}$ thực đo trên LTspice (`[K]`).
- [ ] Cấu hình tầng nhập VLSA (`saen_b` + `tg_gate` hoặc `Mn_pass`) chạy ổn định ở cả $\pm 150\,\text{mV}$ (`[K]`).

---

# CHƯƠNG 9. BỘ CỘNG NHANH 4-BIT CARRY LOOKAHEAD

## 9.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) khai triển $C_1 \dots C_4$ theo $G, P$; (2) hiện thực `CLG` bằng `AOI` + `INV` và đếm transistor; (3) hiểu giới hạn fan-in / độ sâu chuỗi; (4) đo các đường của CLA và so với RCA **trong cùng điều kiện**; (5) nêu điều kiện để CLA có lợi.
- **Kiến thức cần có:** Lab 3 (`AOI`, định cỡ), Lab 6 (`full_adder_1b`, `RCA`).
- **Ghi chú kế hoạch:** Ngoài đề cương / tự chọn; không layout theo roadmap; chỉ dùng cho Lab 10 nếu cung cấp cell dựng sẵn hoặc làm phương án mở rộng.

## 9.2 Giới thiệu chung

**Carry Lookahead (CLA)** tính trước mọi số nhớ **song song** từ $G_i = A_i \cdot B_i$, $P_i = A_i \oplus B_i$ và $C_0$:
$$C_{i+1} = G_i + P_i C_i, \qquad Sum_i = P_i \oplus C_i$$
Cụ thể: $C_1 = G_0 + P_0 C_0$; $C_2 = G_1 + P_1 G_0 + P_1 P_0 C_0$; $C_3 = G_2 + P_2 G_1 + P_2 P_1 G_0 + P_2 P_1 P_0 C_0$; $C_4 = G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0 + P_3 P_2 P_1 P_0 C_0$.

## 9.3 Ý nghĩa thực tiễn và ứng dụng

- **Bộ cộng nhanh** là thành phần chủ chốt trong ALU; thực tế dùng **lookahead phân cấp** hoặc **bộ cộng tiền tố** (Kogge–Stone, Brent–Kung) có độ sâu $O(\log_2 N)$.
- **Giới hạn Fan-in:** Trong CMOS, lookahead phẳng bị chặn ở cỡ 4 bit vì chuỗi 5 transistor nối tiếp làm tăng trễ nội và diện tích.

## 9.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| `CLG` | Khối tạo số nhớ Lookahead (`clg_4b`) | Gồm 4 cổng `AOI` + 4 `INV` (`76 T`) |
| `AOI54321` | Cổng `AOI` có nhánh dài $1 \dots 5$ | Chuỗi 5 NMOS, 5 PMOS |
| Fan-in | Số ngõ vào / độ sâu chuỗi nối tiếp | Giới hạn thực tế $\le 4\text{–}5$ |
| Đường $A, B \to S/C$ | Đường đi qua tầng `PG` | Thường chậm hơn đường $C_0$ |

## 9.5 Mô hình và công thức cốt lõi

### A. Đếm transistor khối `CLG` (`76 T`) và toàn `CLA 4-bit` (`132–164 T`)
| Cổng | Nhánh NMOS | NMOS = PMOS | Độ sâu N/P | Cỡ cùng sức kéo (N, P) |
| :--- | :--- | :---: | :---: | :---: |
| `AOI21` ($C_1$) | 1, 2 | 3 | 2 / 2 | $8\lambda_{DR}, 24\lambda_{DR}$ |
| `AOI321` ($C_2$) | 1, 2, 3 | 6 | 3 / 3 | $12\lambda_{DR}, 36\lambda_{DR}$ |
| `AOI4321` ($C_3$) | 1, 2, 3, 4 | 10 | 4 / 4 | $16\lambda_{DR}, 48\lambda_{DR}$ |
| `AOI54321` ($C_4$) | 1, 2, 3, 4, 5 | 15 | 5 / 5 | $20\lambda_{DR}, 60\lambda_{DR}$ |
| **Tổng AOI** | — | **$34 + 34 = 68\,\text{T}$** | — | (+4 `INV` $= \mathbf{76\,\text{T}}$) |

- `pg_cell`: `NAND2` (4T) + `INV` (2T) + `xor_tg` (`4–8 T`) $= 10\text{–}14\,\text{T}$; `sum_cell`: `4–8 T`.
- **Tổng `cla_adder_4b` = $132\text{–}164\,\text{T}$** (với `xor_tg 8T`: **$164\,\text{T}$**, so với `RCA 112 T` $\implies +18$% đến $+46$%).
- **$\Sigma W$ (diện tích):** `CLG` cỡ cố định $8\lambda/24\lambda$: $\Sigma W \approx 1152\lambda_{DR}$; cỡ cùng sức kéo: $\approx 2288\lambda_{DR}$ (so với `RCA 4-bit` $= 2112\lambda_{DR}$).

### B. Tải lên tầng `PG` và đường tới hạn thực
Số nhánh nối vào: $P_1, P_2$ xuất hiện **6 lần** trong `CLG`. Với cỡ $8\lambda/24\lambda$ ($32\lambda$ mỗi lần vào), $P_1, P_2$ gánh $6 \times 32\lambda_{DR} = \mathbf{192\lambda_{DR}} \approx 12 \times C_{in}(\text{INV\_X1})$ ($\approx \mathbf{125\,\text{fF}}$ với $T_{ox}=9{,}5\,\text{nm}$ `[PDK]`). Tải này làm tầng `PG` (`xor_tg`) chậm đi, nên đường **$A, B \to C_4 / S_3$** thường tới hạn hơn đường $C_0$.

### C. Ước lượng thô trễ $C_0 \to C_4$
Tầng `AOI54321` + `INV` cho $t(C_0 \to C_4) \approx 115\,\text{ps}$ (so với `RCA` 4 tầng $\approx 240\,\text{ps}$ $\implies$ cải thiện cỡ $\sim 50$% riêng đường $C_0 \to C_4$ `[suy dẫn thô; K]`). Không khẳng định *"nhanh hơn trên 60%"* trước khi đo.

![Kiến trúc bộ cộng nhanh 4-bit CLA](../02%20-%20Student%20Workbook/images/cla_4bit_architecture.png)

![Sơ đồ khối tạo Carry Lookahead CLG](../02%20-%20Student%20Workbook/images/clg_carry_logic_schematic.png)

![Tai Fan-in tren cac co P_i, G_i va so sanh Sigma W](images/lt09_cla_clg_fanin.png)

## 9.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng ($\ge 6$ tổ hợp, gồm $C_0=1$) | `.tran` + `.meas FIND` | Đúng bảng chân trị | Mốc lấy mẫu cuối chu kỳ |
| $C_0 \to C_4, C_0 \to S_3$ | $A=1111, B=0000$, xung $C_0$ | 1 tầng `AOI` + `INV` | Đường này **không** gồm tầng `PG` |
| $A, B \to C_4, S_3$ | Xung $A_0$ (ca $G_0$ và ca $P_0$) | Chậm hơn đường $C_0$ | Chọn ca có chuyển carry thật |
| So sánh với `RCA` (Lab 6) | Cùng nguồn lái, tải $50\,\text{fF}$ | Rút ngắn đường carry | So sánh lệch tải/nguồn lái |

## 9.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "CLA luôn nhanh hơn RCA" | Phụ thuộc $N$, định cỡ và tải `PG`; ở 4 bit lợi ích vừa phải |
| "Chỉ cần đo đường $C_0 \to C_4$" | Đường thực của phép cộng bắt đầu từ $A, B$ qua tầng `PG` |
| "Số transistor tăng đúng 19,6%" | Phụ thuộc kiến trúc `xor_tg` ($4\text{–}8\,\text{T}$): tăng $18\text{–}46$% |

## 9.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Ý tưởng tính trước carry (2 phút); (2) Khai triển $C_1 \dots C_4$ và `AOI` tương ứng (3 phút); (3) Fan-in 5 và tải nặng $192\lambda_{DR}$ trên `P1, P2` (3 phút); (4) Cách so sánh công bằng với `RCA` (2 phút).

**Câu hỏi vấn đáp:**
1. *Vì sao $C_4$ cần cổng 5 nhánh?* — Vì có 5 số hạng từ $G_3$ đến $P_3 P_2 P_1 P_0 C_0$.
2. *Điều kiện để CLA nhanh hơn đáng kể so với RCA?* — $N$ lớn, định cỡ hợp lý, dùng lookahead phân cấp.
3. *Vì sao đo $C_0 \to C_4$ chưa đủ?* — Bỏ qua tầng `PG` (vốn chịu tải nặng từ `CLG`).
4. *Vì sao `P1, P2` nặng tải nhất?* — Xuất hiện 6 lần trong 4 cổng của `CLG`.
5. *Mở rộng lên 16 bit thế nào?* — Lookahead phân cấp theo nhóm 4 bit ($P_G, G_G$).

**Tiêu chí đạt:** Khai triển đúng; đếm `T` và $\Sigma W$; đo đủ 4 đường; so sánh cùng điều kiện với `RCA`.

## 9.9 Liên hệ và tài liệu đọc
- Lab 10 dùng `RCA` (mặc định `404 T`) hoặc `CLA` (tùy chọn `456 T`). Tài liệu: Weste & Harris; Rabaey et al.

## 9.10 Việc giảng viên phải xác nhận trước buổi dạy
- [ ] Số `T` và $\Sigma W$ thực tế theo schematic cuối (`xor_tg` `4λ/12λ` hay `4λ/8λ`) (`[K]`).
- [ ] $t(C_0 \to C_4)$, $t(C_0 \to S_3)$, $t(A,B \to C_4)$, $t(A,B \to S_3)$ của `CLA` vs `RCA` cùng điều kiện (`[K]`).

---

# CHƯƠNG 10. ĐỒ ÁN TÍCH HỢP: ALU 4-BIT ĐĂNG KÝ NGÕ RA

## 10.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) tích hợp các khối thành hệ phân cấp `alu_4b_reg`; (2) lập ngân sách thời gian với mô hình ngõ vào rõ ràng; (3) kiểm chứng chức năng bằng 6 lệnh bao phủ cờ `Z, C_out`; (4) hoàn tất DRC, LVS, PEX cho **lát cắt 1-bit (`alu_1b_slice`, `88 T`)**; (5) đánh giá ảnh hưởng của PEX lên $f_{\max}$; (6) ước lượng $IR\text{-drop}$ qua $R_{eff} \cdot I_{peak}(V_{DD})$.
- **Kiến thức cần có:** Lab 1–3, 5, 6 (bắt buộc); Lab 4, 9 (tùy chọn / dùng cell dựng sẵn).
- **Kế hoạch 2 buổi ($2 \times 135$ phút):** Buổi 1: Schematic toàn chip + mô phỏng 6 lệnh & quét $T_{clk}$; Buổi 2: Layout lát cắt `alu_1b_slice` + DRC + LVS + PEX.

## 10.2 Giới thiệu chung

**ALU 4-bit** nhận hai toán hạng `A[3:0]`, `B[3:0]`, `C_in` và mã lệnh `OP[1:0]` chọn `ADD/AND/OR/XOR`; kết quả qua `MUX 4:1` từng bit, được chốt đồng bộ bởi thanh ghi `DFF`, kèm cờ `Z` và `C_out`.

## 10.3 Ý nghĩa thực tiễn và ứng dụng

- **Quy trình tích hợp Sign-off:** Thiết kế phân cấp, kiểm chứng schematic $\to$ layout $\to$ DRC/LVS $\to$ PEX $\to$ hậu kiểm thời gian.
- **Timing Closure & Toàn vẹn nguồn:** Ngân sách thời gian trên đường tới hạn; sụt áp $IR\text{-drop}$ trên đường nguồn.

## 10.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| `alu_1b_slice` | Lát cắt 1 bit: `1 FA + 1 Logic + 1 MUX4 + 1 DFF` | Tổng **`88 T`** (`28 + 20 + 18 + 22`) |
| Đường tới hạn | Đường dài nhất tới thanh ghi ngõ ra/cờ | Gồm `NOR4` cho cờ `Z` |
| `IR-drop` | Sụt áp $\Delta V = I_{peak}(V_{DD}) \cdot R_{eff}$ | Phải chèn $R_{eff}$ hoặc tính từ $R_{\text{vòng}}$ |
| PEX (3 lần chạy) | Pre-layout / chỉ `AS,AD` / Full PEX | Tách đóng góp tụ khuếch tán và dây nối |

## 10.5 Mô hình và công thức cốt lõi

### A. Ngân sách Transistor chuẩn hóa (`[suy dẫn]`, đã kiểm bằng `verify_lab10_new.py`)
| Khối chức năng | Cấu thành | Số T |
| :--- | :--- | :---: |
| **Bộ cộng 4-bit** | Mặc định `RCA` (`4 × 28 T`) / Tùy chọn `CLA` (`164 T` với `8T` XOR) | **`112 T`** / `164 T` |
| **Khối Logic 4-bit** | `4 × (NAND2+INV 6T + NOR2+INV 6T + XOR 8T/6T)` | **`80 T`** (hoặc `72 T`) |
| **`mux4_4b`** | `4 × mux4_tg` (`18 T` từ Lab 4) | **`72 T`** |
| **Thanh ghi `dff_reg4`** | `4 × dff_ms_x1` (`22 T` từ Lab 5) | **`88 T`** |
| **Khối cờ (`flag_unit`)** | `NOR4` (`8 T`) + `DFF_Z` (`22 T`) + `DFF_Cout` (`22 T`) | **`52 T`** |
| **TỔNG TOÀN CHIP** | **Baseline `RCA`: `404 T`** / **Optional `CLA` (`8T` XOR): `456 T`** | **`404 T` / `456 T`** |
| **Lát cắt 1-bit (`alu_1b_slice`)** | `1 FA (28T) + 1 Logic (20T) + 1 MUX4 (18T) + 1 DFF (22T)` | **`88 T`** |

### B. Ngân sách thời gian & mục tiêu $f_{\max} \ge 1{,}0\,\text{GHz}$
Sử dụng số liệu đã hiệu chỉnh của Lab 4, 5, 6, 9 (Pre-layout):
$$T_{clk,\min} = t_{c-q} + t_{\text{Adder}} + t_{\text{MUX4}} + t_{\text{NOR4}} + t_{setup} + t_{skew}$$
- $t_{c-q} = 144\,\text{ps}$, $t_{setup} = 76\,\text{ps}$ (Lab 5), $t_{\text{MUX4}} = 95\,\text{ps}$ (Lab 4), $t_{\text{NOR4}} = 55\,\text{ps}$, $t_{skew} = 40\,\text{ps}$.
- **Baseline RCA ($t_{RCA} \approx 240\,\text{ps}$):** $T_{clk,\min} \approx \mathbf{650\,\text{ps}} \implies f_{\max,pre} \approx \mathbf{1{,}54\,\text{GHz}}$ (`[suy dẫn]`).
- **Optional CLA ($t_{CLA} \approx 150\,\text{ps}$):** $T_{clk,\min} \approx \mathbf{560\,\text{ps}} \implies f_{\max,pre} \approx \mathbf{1{,}79\,\text{GHz}}$ (`[suy dẫn]`).
- **Lưu ý:** Sau PEX, trễ thường tăng $30\text{–}50$%, nên $f_{\max} \ge 1{,}0\,\text{GHz}$ là **mục tiêu cần kiểm chứng SPICE** (`[K]`). Kiểm thử chức năng chuẩn chạy ở $f_{clk} = 200\,\text{MHz}$ ($T = 5\,\text{ns}$).

### C. Quy ước cờ & Chương trình thử 6 vector (`[suy dẫn]`)
Cờ `Z` và `C_out` tính **trước** thanh ghi ngõ ra (`res[3:0]`), cùng chốt tại sườn lên `CLK`.
1. `ADD 5+3+0` (`0101 + 0011, Cin=0`) $\to$ `OUT=1000`, `Cout=0`, `Z=0`
2. `ADD 12+4+0` (`1100 + 0100, Cin=0`) $\to$ `OUT=0000`, `Cout=1`, `Z=1`
3. `ADD 7+8+1` (`0111 + 1000, Cin=1`) $\to$ `OUT=0000`, `Cout=1`, `Z=1`
4. `AND 10&12` (`1010 & 1100`) $\to$ `OUT=1000`, `Cout=0`, `Z=0`
5. `OR 10|5` (`1010 | 0101`) $\to$ `OUT=1111`, `Cout=0`, `Z=0`
6. `XOR 9^9` (`1001 ^ 1001`) $\to$ `OUT=0000`, `Cout=0`, `Z=1`

### D. Toàn vẹn nguồn ($IR\text{-drop}$)
$\Delta V_{IR} = R_{eff} \cdot I_{peak}(V_{DD})$. Với vòng nguồn chu vi $\sim 1\,\text{mm}$, $R_{\text{vòng}} \approx 11{,}1\,\Omega$ ($R_{eff} \approx 3\text{–}10\,\Omega$) và $I_{peak} \approx 10\text{–}20\,\text{mA} \implies \Delta V_{IR} \approx 30\text{–}200\,\text{mV}$ (`[suy dẫn thô; K]`). Sinh viên đo `I_peak(Vdd)` và nhân $R_{eff}$ kèm giả định.

![Kiến trúc hệ thống ALU 4-bit có thanh ghi](../02%20-%20Student%20Workbook/images/alu_4bit_top_architecture.png)

![Ngan sach thoi gian Pre-layout va Pham vi Layout lat cat 1-bit alu_1b_slice](images/lt10_alu_critical_path_slice.png)

## 10.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng 6 lệnh | `.tran` ở $200\,\text{MHz}$ ($T=5\,\text{ns}$) | Khớp bảng 6 vector | Khởi tạo `.ic` cho DFF; nối nhầm `NOR4` sau DFF |
| Quét $T_{clk,\min}$ | `.step param Tclk` | $\approx 650\,\text{ps}$ (RCA) / $560\,\text{ps}$ (CLA) | Chỉ thử 1 điểm $1{,}0\,\text{ns}$ |
| PEX 3 lần chạy | Pre / chỉ `AS,AD` / Full PEX trên `alu_1b_slice` | $f_{\max,pex}$ giảm $30\text{–}50$% | Quên tách đóng góp |
| $IR\text{-drop}$ | $R_{eff} \cdot I_{peak}(V_{DD})$ | Báo cáo kèm giả định | Nguồn lý tưởng ra `0.000 mV` |
| DRC, LVS `alu_1b_slice` | Electric VLSI | 0 lỗi DRC; `MATCH` | Lộ đường dẫn đáp án |

## 10.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "Đạt $1{,}0\,\text{GHz}$ ở schematic là đạt ở chip" | PEX làm tăng trễ $30\text{–}50$%; cần kiểm chứng sau PEX |
| "$IR\text{-drop} = 0$ trong mô phỏng" | Nguồn lý tưởng không có điện trở dây |
| "Cờ `Z` không ảnh hưởng đường tới hạn" | `NOR4` nằm trước `DFF_Z` nên cộng thẳng vào $t_{comb}$ |

## 10.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Kiến trúc ALU `404T`/`456T` và lát cắt `88T` (2 phút); (2) Ngân sách thời gian có `NOR4` (3 phút); (3) Quy ước cờ & 6 lệnh test (2 phút); (4) DRC/LVS/PEX lát cắt 1-bit và $IR\text{-drop}$ (3 phút).

**Câu hỏi vấn đáp:**
1. *Đường tới hạn của ALU đi qua những khối nào?* — `DFF -> Adder -> MUX4 -> NOR4(cờ Z) -> DFF_Z`.
2. *Vì sao phải nối `NOR4` trước thanh ghi ngõ ra?* — Để cờ `Z` chốt cùng nhịp xung với `OUT[3:0]`.
3. *PEX làm tần số tăng hay giảm; vì sao?* — Giảm; do thêm điện dung khuếch tán và dây nối.
4. *Vì sao $IR\text{-drop}$ không hiện ở mô phỏng schematic?* — Nguồn `Vdd` và dây nối lý tưởng ($R = 0$).
5. *Vì sao vẽ layout lát cắt 1-bit `alu_1b_slice` thay vì toàn chip?* — Chứa đủ khối đại diện (`88 T`), vừa quỹ 135' để hoàn tất DRC, LVS và PEX sâu.

**Tiêu chí đạt:** 6/6 lệnh đúng; quét tìm $T_{clk,\min}$; layout `alu_1b_slice` 0 lỗi DRC & LVS `MATCH`; PEX 3 lần chạy và $IR\text{-drop}$ kèm giả định.

## 10.9 Liên hệ và tài liệu đọc
- Tổng hợp Lab 1–9. Tài liệu: Weste & Harris; Rabaey et al. (System / Datapath Design).

## 10.10 Việc giảng viên phải xác nhận trước buổi dạy
- [x] Số đếm `404 T / 456 T / 88 T` và 6 lệnh kiểm thử đã kiểm bằng `python scripts/verify_lab10_new.py`.
- [ ] Cell dựng sẵn (`mux4_tg`, `cla_adder_4b` nếu dùng) đã nằm trong gói của sinh viên (`[K]`).
- [ ] Số đo $T_{clk,\min}$ trước và sau PEX trên `alu_1b_slice` (`[K]`).
