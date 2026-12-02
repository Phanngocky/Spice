# LÝ THUYẾT DÀNH CHO GIẢNG VIÊN — LAB 6 VÀ LAB 7

> **Nhãn số liệu:** **`[PDK]`** trích từ [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt); **`[suy dẫn]`** tính tay/đếm theo mô hình bậc hai; **`[K]`** cần giảng viên xác nhận bằng chạy thực tế trên LTspice/Electric.  
> **Tham số chuẩn (`[PDK]`/`[suy dẫn]`):** $V_{DD} = 5{,}0\,\text{V}$; `INV_X1`: $4\lambda_{DR}/12\lambda_{DR}$; $R_{on,n0} \approx 969\,\Omega$, $R_{on,p0} \approx 992\,\Omega$; $V_M(\text{INV\_X1}) \approx 2{,}45\,\text{V}$; $C_{in}(\text{INV\_X1}) \approx 11{,}43\,\text{fF}$.

---

# CHƯƠNG 6. BỘ CỘNG TOÀN PHẦN 1-BIT

## 6.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) viết và chứng minh các hàm `Sum`, `Cout`; (2) dựng `Mirror Adder` `28 T` và đếm transistor từng khối; (3) hiểu vì sao đường carry quyết định tốc độ và vì sao `Cin` nên đặt gần ngõ ra; (4) đo trễ từng đường và trễ chuỗi RCA 4-bit theo $N$; (5) so sánh định tính với bộ cộng cổng truyền (`TG Adder`) trong cùng điều kiện.
- **Kiến thức cần có:** Lab 2, 3 (định cỡ, nút nội, $g/p$), Lab 4 (`TG`, `XOR`/`MUX`).
- **Sản phẩm dùng lại:** `full_adder_1b` (`28 T`) và `xor_tg` cho Lab 9, 10.

## 6.2 Giới thiệu chung

**Bộ cộng toàn phần** cộng 3 bit $A, B, C_{in}$, cho tổng $Sum$ và số nhớ $C_{out}$:
$$Sum = A \oplus B \oplus C_{in}, \qquad C_{out} = A \cdot B + C_{in} \cdot (A + B)$$
Đặt $G = A \cdot B$ (*generate*) và $P = A \oplus B$ (*propagate*): $C_{out} = G + P \cdot C_{in}$. Khi $P = 1$, số nhớ **truyền** $C_{in}$ sang $C_{out}$; khi $P = 0$ ($A = B$), $C_{out} = A$. Ghép $N$ bộ cộng 1-bit thành **bộ cộng gợn sóng (RCA)** cho phép cộng $N$ bit, nhưng số nhớ phải lan truyền qua mọi tầng.

## 6.3 Ý nghĩa thực tiễn và ứng dụng

- **Bộ cộng là lõi của ALU**, bộ nhân–tích lũy (MAC), bộ tính địa chỉ, bộ đếm; hiệu năng nhiều hệ thống bị giới hạn bởi đường carry.
- **Quyết định kiến trúc cộng** (RCA, carry-lookahead, carry-select, prefix) là bài toán thiết kế kinh điển; các FPGA hiện đại thường có **chuỗi carry chuyên dụng** (dedicated carry chain).
- **Mirror Adder** là cấu trúc mẫu mực để học cách tái sử dụng tín hiệu trung gian ($\overline{C_{out}}$ dùng cho tổng) và cách đếm/định cỡ khối phức tạp.
- **So sánh số transistor với hiệu năng:** Ít transistor hơn (`TG Adder`) không đồng nghĩa nhanh hơn; kết luận phụ thuộc điều kiện lái và tải.

## 6.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| $G, P$ | $G = A \cdot B$; $P = A \oplus B$ | Dạng $P = A + B$ cũng dùng trong CLA |
| Majority | Hàm $C_{out} = \text{maj}(A, B, C_{in})$ | Tự đối ngẫu (self-dual) |
| Tự đối ngẫu | $f(\overline{A}, \overline{B}, \overline{C}) = \overline{f(A, B, C)}$ | Cho phép PUN có cùng topology với PDN |
| `Mirror Adder` | Cấu trúc PUN và PDN cùng topology | Tổng `28 T` |
| `RCA` | $N$ bộ cộng nối đuôi carry | Trễ $\propto N$ |
| Đường tới hạn | Đường dài nhất từ ngõ vào đến ngõ ra | $C_{in} \to C_{out}$ lặp $N$ lần |

## 6.5 Mô hình và công thức cốt lõi

### A. Khối Carry (`10 T` + `2 T` INV = `12 T`)
$$\overline{C_{out}} = \overline{A \cdot B + C_{in} \cdot (A + B)}$$
- PDN: $(A \text{ nối tiếp } B) \parallel [C_{in} \text{ nối tiếp } (A \parallel B)] \implies 5$ NMOS.
- PUN: **cùng topology** (nhờ tính tự đối ngẫu) $\implies 5$ PMOS.
- Độ sâu chuỗi tối đa $= 2 \implies W_n = 8\lambda_{DR}, W_p = 24\lambda_{DR}$.

### B. Khối Sum (`14 T` + `2 T` INV = `16 T`)
$$Sum = A \cdot B \cdot C_{in} + \overline{C_{out}} \cdot (A + B + C_{in})$$
Biểu thức này **bằng $Sum$** (đã kiểm đủ 8 tổ hợp). Vì PDN thực hiện hàm này và cổng CMOS đảo nên **nút ra của tầng là $\overline{Sum}$**; Inverter đệm cho ra $Sum$ *(tránh lỗi nhãn phổ biến viết "$\overline{Sum} = \dots$" cho biểu thức PDN)*.
- PDN: nhánh $A \cdot B \cdot C_{in}$ (3 nối tiếp) song song nhánh $[\overline{C_{out}} \text{ nối tiếp } (A \parallel B \parallel C_{in})] \implies 3 + 1 + 3 = 7$ NMOS; PUN: $7$ PMOS.
- Độ sâu chuỗi $= 3 \implies W_n = 12\lambda_{DR}, W_p = 36\lambda_{DR}$.
- **Tổng Mirror Adder = $10 + 2 + 14 + 2 = \mathbf{28\,\text{T}}$.**

### C. Đường tới hạn và vị trí `Cin`
- $C_{in} \to \overline{C_{out}} \to C_{out}$: **2 tầng**; $C_{in} \to \overline{C_{out}} \to \overline{Sum} \to Sum$: **3 tầng** (chậm hơn). $A \to Sum$ khi $B = C_{in} = 0$ chỉ qua 2 tầng.
- Đặt `Cin` **sát ngõ ra** (`Out - Cin - (A // B) - GND`) giúp nút nội cụm `(A // B)` đã thiết lập sẵn bởi $A, B$ đến sớm. Mức lợi cụ thể khi đảo vị trí cần đo kiểm (`[K]`).

### D. Trễ RCA và tổng bề rộng $\Sigma W$
- Với bit MSB của RCA $N$-bit: $T \approx t(A \to C_{out}) + (N - 1) \cdot t(C_{in} \to C_{out}) + t(C_{in} \to Sum)$ (tuyến tính theo $N$).
- **Tải thật trên chân `Cin`:** Carry ($8\lambda + 24\lambda$) + Sum nhánh nối tiếp ($12\lambda + 36\lambda$) + Sum nhánh song song ($12\lambda + 36\lambda$) $= \mathbf{128\lambda_{DR}} = 8 \times \text{INV\_X1}$ (`[suy dẫn]`).
- **Tổng $\Sigma W$:** Carry $160\lambda_{DR} +$ Sum $336\lambda_{DR} +$ 2 INV $32\lambda_{DR} = \mathbf{528\lambda_{DR}}$ mỗi bit; RCA 4-bit $= \mathbf{2112\lambda_{DR}}$ (`[suy dẫn]`, dùng để so sánh ở Lab 9).

### E. `TG Adder` (`22 T` dạng module / `16 T` tối ưu)
- `xor_tg` (`8 T` = 2 INV + 2 TG): $P = A \oplus B$ (`8 T`), $Sum = P \oplus C_{in}$ (`8 T`), $C_{out} = \text{MUX}(P ? C_{in} : A)$ (`4 T` + `2 T` INV tạo $\overline{P}$) $\implies \mathbf{22\,\text{T}}$.
- Carry đi qua TG (không khôi phục) $\implies$ chuỗi $N$ tầng không đệm có trễ $\propto N^2$ (Elmore). Không kết luận `TG Adder` nhanh hơn khi chưa so cùng điều kiện lái và tải.

### F. Layout (`Euler`)
Chuỗi Euler của PDN Carry: **`B, A, Cin, A, B`** (dùng chung cho PUN). `Mirror Adder` có 14 cặp N/P ($\ge 70\lambda_{DR}$ đến $\approx 112\lambda_{DR}$ `[suy dẫn; K]`), không phù hợp vẽ tay từ đầu trong một buổi 135'.

![Sơ đồ nguyên lý Mirror Adder 28T](../02%20-%20Student%20Workbook/images/mirror_adder_schematic.png)

![Sơ đồ nguyên lý TG Adder](../02%20-%20Student%20Workbook/images/tg_adder_schematic.png)

![Duong toi han Mirror Adder 28T va tre chuoi RCA tuyen tinh vs TG Adder](images/lt06_mirror_adder_rca.png)

## 6.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng 8 tổ hợp (`Ex6.2`) | `.tran` 8 trạng thái + `.meas FIND` | `Sum, Cout` đúng bảng chân trị | **Đặt `Va TD=40n, Vb TD=20n, Vcin TD=10n` để quét `000 -> 111` khớp nhãn `sum_000..sum_111`** |
| $C_{in} \to C_{out}$ ($P=1$, `Ex6.3`) | $A=5\text{V}, B=0$, xung `Cin` | 2 tầng | Cần đúng ca $P = 1$ |
| $A \to C_{out}, A \to Sum$ (`Ex6.3`) | $B=5\text{V}$ vs $B=0$ | Ca $C_{out}$ đổi chậm hơn | Ca $C_{out}$ đứng yên che khuất đường chậm |
| $C_{in} \to Sum$ (`Ex6.3`) | $A=5\text{V}, B=0$, xung `Cin` | Chậm nhất (3 tầng) | |
| Đảo vị trí `Cin` (`Ex6.3`) | Đổi thứ tự trong netlist | Khác biệt nhỏ nhưng đo được `[K]` | |
| RCA $N = 1 \dots 4$ (`Ex6.4`) | $A=1111, B=0000$, xung $C_{in0}$ | $t(N)$ tuyến tính theo $N$ | Chỉ đo $N=4$ không thấy quy luật |
| Đếm T, $\Sigma W$ | Từ schematic | `28 T`; $528\lambda_{DR}$ | Nhầm $5+5$ và $7+7$ thành $4+4, 6+6$ |

## 6.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "$C_{in} \to C_{out}$ nhanh gấp đôi $A \to Sum$" | Cùng số tầng (2 tầng); không đặt ngưỡng cứng |
| "Nhiều transistor hơn thì chậm hơn" | Phụ thuộc cấu trúc, tính khôi phục và tải |
| "PUN phải là đối ngẫu của PDN" | Hàm tự đối ngẫu cho phép cùng topology |
| "Nhãn `Sum` trong PDN là $\overline{Sum}$" | PDN thực hiện biểu thức của `Sum`, ngõ ra tầng là $\overline{Sum}$ |

## 6.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Bảng chân trị và $G, P$ (2 phút); (2) Khối Carry $5+5$ và tính tự đối ngẫu (3 phút); (3) Khối Sum tái sử dụng $\overline{C_{out}}$, đếm `28 T` (3 phút); (4) Đường tới hạn và RCA tuyến tính (2 phút).

**Câu hỏi vấn đáp:**
1. *Vì sao đường $C_{in} \to Sum$ dài hơn $C_{in} \to C_{out}$?* — Vì `Sum` dùng $\overline{C_{out}}$, thêm một tầng logic.
2. *Khối Carry có bao nhiêu NMOS và vì sao PUN dùng cùng cấu trúc?* — 5 NMOS; vì hàm majority tự đối ngẫu.
3. *`Cin` nên đặt gần ngõ ra hay gần đất?* — Gần ngõ ra để nút nội đã thiết lập sẵn trước khi `Cin` chuyển.
4. *Trễ RCA 4-bit ước lượng thế nào?* — $4 \times t(C_{in} \to C_{out})$ với tải thật của tầng sau ($128\lambda_{DR}$).
5. *`TG Adder` ít transistor hơn; khi nào nó chậm hơn?* — Khi ghép chuỗi không đệm ($O(N^2)$) hoặc nguồn lái yếu.

**Tiêu chí đạt:** 8 tổ hợp `000 -> 111` đúng thứ tự và nhãn; đếm đúng `28 T`; bảng trễ 4 đường; $t(N)$ cho $N = 1 \dots 4$; nhận xét có điều kiện về `TG Adder`.

## 6.9 Liên hệ và tài liệu đọc
- Lab 9 mở rộng sang `CLA` và so sánh với `RCA` này; Lab 10 dùng `full_adder_1b` (baseline `404 T`) hoặc `CLA` (`456 T`). Tài liệu: Weste & Harris; Rabaey et al. (Datapath / Arithmetic).

## 6.10 Việc giảng viên phải xác nhận trước buổi dạy
- [x] Chuỗi `PULSE` 8 trạng thái `Ex6.2` đã kiểm bằng `python scripts/verify_pulse_sequences.py`.
- [ ] Số đo $t_{pd}$ 4 đường, hiệu ứng đảo vị trí `Cin`, và độ dốc $t(N)$ RCA 4-bit (`[K]`).
- [ ] Cấu hình `TG Adder` (`22 T` vs `16 T`) nếu cho sinh viên mô phỏng mở rộng (`[K]`).

---

# CHƯƠNG 7. LOGIC ĐỘNG VÀ DOMINO CMOS

## 7.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) giải thích nguyên lý Precharge–Evaluate và nút động; (2) tính độ sụt do chia sẻ điện tích và điều kiện áp dụng công thức; (3) hiểu vai trò và đánh đổi hai đại lượng của Keeper; (4) hiểu vì sao logic động thuần không ghép nối tiếp và cách Domino giải quyết; (5) so sánh có điều kiện với logic tĩnh.
- **Kiến thức cần có:** Lab 1, 2 ($V_M$, trễ), Lab 4 (Weak `'1'`, body effect).
- **Ghi chú kế hoạch:** Lab 7 là bài tự chọn (roadmap đề xuất), không có layout.

## 7.2 Giới thiệu chung

**Logic động** dùng một **nút động `X`** lưu điện tích. Trong pha **Precharge** (`CLK = 0`), `X` nạp lên $V_{DD}$ qua `M_pre` (PDN bị ngắt nhờ transistor chân `M_eval`). Trong pha **Evaluate** (`CLK = 1`), `M_eval` mở; nếu PDN dẫn thì `X` xả xuống `0`, nếu không `X` **giữ điện tích** trên tụ $C_X$. **Domino** thêm một **Inverter đệm** sau `X` để ngõ ra `Y` luôn bắt đầu ở `0` khi vào Evaluate và chỉ **tăng đơn điệu** $0 \to 1$, giúp ghép nối tiếp nhiều tầng không bị xả sai.

## 7.3 Ý nghĩa thực tiễn và ứng dụng

- **Giảm tải ngõ vào và diện tích:** Chỉ cần $N$ NMOS cho $N$ ngõ vào (so với $2N$). Ví dụ `OR4`: $\Sigma W \approx 62\lambda_{DR}$ so với $224\lambda_{DR}$ của `NOR4 + INV` cùng sức kéo; $C_{in}$ một ngõ là $4\lambda_{DR}$ so với $52\lambda_{DR}$ (`[suy dẫn]`).
- **Ứng dụng hiện đại:** Nguyên lý nút động thả nổi và khuếch đại tái tạo là cốt lõi của **bitline bộ nhớ SRAM/DRAM (Lab 8)**, đường so khớp CAM và register file tốc độ cao.

## 7.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| Precharge, Evaluate | Hai pha xung nhịp | Với `M_pre` PMOS: Precharge `CLK = 0`, Evaluate `CLK = 1` |
| Nút động `X` | Nút lưu điện tích | Có dòng rò $\implies$ quy định tần số tối thiểu |
| `M_eval` (Foot) | Transistor chân ngắt xả khi Precharge | |
| Keeper | PMOS yếu hồi tiếp từ `Y` giữ `X` cao | Đánh đổi tốc độ / độ bền |
| Chia sẻ điện tích | Điện tích `X` chia với nút nội `n_int` | Cần nút nội cô lập (không có ở `OR4` có foot) |
| Domino | Dynamic + Inverter đệm | Ngõ ra đơn điệu tăng ($0 \to 1$) |

## 7.5 Mô hình và công thức cốt lõi

### A. `OR4` Domino (`9 T`)
PDN: 4 NMOS ($4\lambda_{DR}$) song song; `M_eval` $8\lambda_{DR}$; `M_pre` $12\lambda_{DR}$; Inverter đệm $16\lambda_{DR}/8\lambda_{DR}$ (**low-skew**); `Keeper` ($4\lambda_{DR}/4\lambda_{DR}$). Tổng $= 4 + 1 + 1 + 2 + 1 = \mathbf{9\,\text{T}}$ (`OR4` tĩnh $= 10\,\text{T}$; lợi thế nằm ở $\Sigma W = 62\lambda_{DR}$ vs $224\lambda_{DR}$).

### B. Chia sẻ điện tích (`Ex7.1`)
Nút `X` ($C_X$, ban đầu $V_{DD}$) nối qua NMOS trên với nút nội $C_{int}$ (ban đầu `0`). Nếu hai nút cân bằng:
$$V'_X = V_{DD} \frac{C_X}{C_X + C_{int}}, \qquad \Delta V_X = V_{DD} \frac{C_{int}}{C_X + C_{int}}$$
- **Điều kiện áp dụng:** NMOS trên chỉ nạp $C_{int}$ tới $V_G - V_{tn}(V_{SB}) \approx 3{,}6\text{–}3{,}8\,\text{V}$, nên công thức cân bằng chỉ đúng khi $V'_X \le V_G - V_{tn}$. Với $C_X = 20\,\text{fF}, C_{int} = 14\,\text{fF} \implies V'_X \approx \mathbf{2{,}94\,\text{V}}$ (`[suy dẫn]`).
- **Lật giả & Inverter low-skew ($16\lambda_{DR}/8\lambda_{DR}$):** Có $W_p/W_n = 2 < 3 \implies V_M \approx \mathbf{2{,}27\,\text{V}}$ (`[suy dẫn]`, low-skew), cho lề nhiễu cao hơn ($NM_H = 2{,}94 - 2{,}27 = 0{,}67\,\text{V}$ so với $0{,}49\,\text{V}$ của `INV_X1`).
- **Mạch thử phải là 2 NMOS nối tiếp (`Ex7.1`):** Trong `OR4` có foot, ở Evaluate `M_eval` nối `n_eval` xuống đất nên không có nút cô lập; phải dùng mạch 2 NMOS xếp chồng có `.ic V(n_int)=0`.

### C. Keeper và đánh đổi hai đại lượng (`Ex7.3`)
Keeper phải yếu hơn đường PDN xấu nhất. Ước lượng thô dòng keeper ($W = 2\lambda, 4\lambda, 6\lambda, 8\lambda$): $0{,}30; 0{,}59; 0{,}89; 1{,}18\,\text{mA}$ so với PDN đơn $\approx 1{,}7\,\text{mA}$ (tỉ lệ $17$% đến $69$% `[suy dẫn]`). Nên làm yếu bằng **tăng $L$** ($4\lambda_{DR}$) thay vì giảm $W < 3\lambda_{DR}$. Khi quét keeper phải đo **2 đại lượng**: $t_{pd,eval}$ (tăng) và $\Delta V_X$ hoặc biên nhiễu (giảm).

### D. Domino & Tần số tối thiểu (`Ex7.5`)
Inverter đệm đảm bảo ngõ ra mỗi tầng chỉ tăng $0 \to 1$ trong Evaluate, ngăn xả sai tầng sau. Tần số tối thiểu bị giới hạn bởi thời gian giữ điện tích $\approx C_X \Delta V / I_{\text{rò}}$.

![Sơ đồ nguyên lý Logic động CMOS](../02%20-%20Student%20Workbook/images/dynamic_cmos_schematic.png)

![Sơ đồ nguyên lý Domino CMOS](../02%20-%20Student%20Workbook/images/domino_logic_schematic.png)

![Pha Precharge Evaluate, Charge Sharing va danh doi Keeper](images/lt07_domino_charge_sharing_keeper.png)

## 7.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng `OR4` (`Ex7.2`) | Precharge `0–10 ns`, Evaluate `10–20 ns` | `X = 5V` ở `9.5n`; `Y` theo vào ở `19.5n` | **Phải đặt `Vclk TD=10n` để Precharge đến trước Evaluate** |
| Chia sẻ điện tích (`Ex7.1`) | 2 NMOS nối tiếp, `.ic V(n_int)=0`, `FROM=10.5n TO=19n` | $V_X$ sụt gần $2{,}94\,\text{V}$ | `Vclk TD=0` làm cửa sổ rơi vào Precharge $\implies$ không thấy sụt áp |
| Ảnh hưởng Keeper (`Ex7.1`) | Có vs không Keeper | Sụt áp nhỏ hơn khi có Keeper | Keeper quá mạnh làm `.meas` thất bại |
| Quét Keeper (`Ex7.3`) | `.step param Wkp` | $t_{pd,eval}$ tăng khi $W_{kp}$ tăng | Chỉ đo 1 đại lượng không thấy điểm tối ưu |
| Domino chuỗi (`Ex7.4`) | 2 cổng động trực tiếp vs có INV | Mạch trực tiếp bị xả sai ở cổng 2 | Sai pha kích thích |

## 7.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "Keeper triệt tiêu hoàn toàn charge sharing" | Chỉ làm giảm/khôi phục chậm; không chặn sụt tức thời |
| "Công thức chia sẻ điện tích luôn đúng" | Bị giới hạn bởi $V_G - V_{tn}(V_{SB})$ |
| "`OR4` domino có charge sharing" | Có foot nối đất ở Evaluate nên không có nút cô lập |
| "Inverter đệm chỉ để đảo mức" | Vai trò chính là tạo tính đơn điệu ($0 \to 1$) cho Domino |

## 7.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Precharge–Evaluate (3 phút); (2) Chia sẻ điện tích và điều kiện $V_G - V_{tn}$ (3 phút); (3) Keeper và đánh đổi 2 đại lượng (2 phút); (4) Tính đơn điệu của Domino (2 phút).

**Câu hỏi vấn đáp:**
1. *Điều gì khiến hai cổng động ghép trực tiếp bị xả sai?* — Ngõ ra tầng 1 đang ở mức cao lúc bắt đầu Evaluate.
2. *Khi nào $V'_X$ tính bằng công thức cân bằng tụ là đúng?* — Khi $V'_X \le V_G - V_{tn}(V_{SB})$.
3. *Vì sao Keeper dùng $L$ dài?* — Để giảm dòng tranh chấp mà vẫn giữ $W \ge 3\lambda_{DR}$ theo luật DRC.
4. *Vì sao `OR4` có foot không có charge sharing ở Evaluate?* — Foot nối nút nội chung xuống đất.
5. *Điều gì quy định tần số xung nhịp tối thiểu?* — Dòng rò làm xả dần điện tích nút động `X`.

**Tiêu chí đạt:** `OR4` đúng pha `TD=10n`; mạch thử charge sharing đo đúng cửa sổ Evaluate; đồ thị 2 đại lượng theo $W_{kp}$; thí nghiệm Domino chuỗi; so sánh có điều kiện với `OR4` tĩnh.

## 7.9 Liên hệ và tài liệu đọc
- Lab 8 (bitline thả nổi, Sense Amplifier) dùng trực tiếp khái niệm nút lưu điện tích. Tài liệu: Weste & Harris; Rabaey et al. (Dynamic Logic).

## 7.10 Việc giảng viên phải xác nhận trước buổi dạy
- [x] Pha `Vclk` của `Ex7.1` (`TD=10n`) đã kiểm bằng `python scripts/verify_pulse_sequences.py`.
- [ ] $V_M$ thực đo của Inverter low-skew $16\lambda_{DR}/8\lambda_{DR}$ và $V_{X,\min}$ trong `Ex7.1` (`[K]`).
- [ ] Giá trị $W_{kp}$ ngưỡng mà `.meas` bắt đầu thất bại (`[K]`).
- [ ] Số liệu `OR4` tĩnh ($\Sigma W$, trễ, năng lượng/chu kỳ) trong cùng điều kiện (`[K]`).
