# LÝ THUYẾT DÀNH CHO GIẢNG VIÊN — LAB 4 VÀ LAB 5

> **Nhãn số liệu:** **`[PDK]`** trích từ [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt); **`[suy dẫn]`** tính tay theo mô hình bậc hai; **`[K]`** cần giảng viên xác nhận bằng chạy thực tế trên LTspice/Electric.  
> **Tham số chuẩn (`[PDK]`/`[suy dẫn]`):** $V_{DD} = 5{,}0\,\text{V}$; $V_{tn0} = 0{,}70\,\text{V}$; $\lvert V_{tp0} \rvert = 0{,}80\,\text{V}$; $K'_n = 120\,\mu\text{A/V}^2$; $K'_p = 40\,\mu\text{A/V}^2$; $\gamma_n = 0{,}40\,\text{V}^{1/2}$; $\gamma_p = 0{,}50\,\text{V}^{1/2}$; $2\phi_F = 0{,}70\,\text{V}$; $R_{on,n0} \approx 969\,\Omega$; $R_{on,p0} \approx 992\,\Omega$.

---

# CHƯƠNG 4. CỔNG TRUYỀN (TRANSMISSION GATE) VÀ BỘ DỒN KÊNH

## 4.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) giải thích vì sao NMOS truyền tốt mức `0`, PMOS truyền tốt mức `1`, và vì sao cổng truyền ghép cả hai; (2) tính giới hạn điện áp (Weak `'1'`, Weak `'0'`) có kể body effect; (3) hiểu $R_{TG}$ phụ thuộc điện áp vào và vì sao gần phẳng; (4) dựng `MUX2` (`6 T`), `MUX4` (`18 T`); (5) hiểu tín hiệu **không khôi phục** và hệ quả với chuỗi dài (trễ $\propto N^2$); (6) nhận biết khoảng **chồng dẫn** khi tín hiệu chọn chuyển mức.
- **Kiến thức cần có:** Lab 1 ($R_{on}$, body effect), Lab 2 (trễ Elmore).
- **Ghi chú kế hoạch:** Theo roadmap đề xuất, Lab 4 là bài tùy chọn hoặc gộp vào Lab 6; Lab 5 và Lab 10 cần `tg_gate` / `mux4_tg` dựng sẵn nếu Lab 4 không dạy riêng.

## 4.2 Giới thiệu chung

**Logic truyền qua (pass-transistor logic)** dùng transistor như một **khóa tín hiệu** giữa hai nút, thay vì chỉ như một khóa kéo xuống/lên. Một NMOS đơn truyền được mức thấp nguyên vẹn nhưng chỉ nâng được nút lên tới $V_G - V_{tn}$; một PMOS đơn ngược lại. **Cổng truyền (TG)** nối song song một NMOS (cổng nhận $S$) và một PMOS (cổng nhận $\overline{S}$): với mọi điện áp từ $0$ đến $V_{DD}$ luôn có ít nhất một transistor dẫn tốt, nên TG truyền **biên độ đầy đủ** theo cả hai chiều.

## 4.3 Ý nghĩa thực tiễn và ứng dụng

- **MUX và XOR/XNOR** là khối cơ bản trong datapath, bộ cộng, bộ so sánh; dạng TG tiết kiệm transistor (`MUX2`: $6\,\text{T}$ so với $10\text{–}12\,\text{T}$ của dạng `AOI`).
- **Chốt và flip-flop TG** (Lab 5) dùng TG làm khóa đưa dữ liệu vào và khóa đóng vòng hồi tiếp.
- **Đường định tuyến lập trình được trong FPGA** thường dùng các MUX khóa truyền (*pass-gate*) kèm mạch phục hồi mức; vì vậy hiểu Weak `'1'` và lý do cần phục hồi là hiểu trực tiếp một thiết kế thực tế.
- **Khóa tương tự** trong mạch lấy mẫu–giữ và ADC dùng cùng cấu trúc TG với yêu cầu $R_{on}$ phẳng theo điện áp.
- **Bài học về chuỗi không đệm:** Trễ tăng theo $N^2$ nên thực tế phải chèn bộ đệm Inverter sau mỗi 2–4 TG.

## 4.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| Weak `'1'` | Mức cao NMOS truyền được: $\approx V_G - V_{tn}(V_{SB})$ | $V_{tn}$ tăng theo $V_{SB} = V_{out}$ |
| Weak `'0'` | Mức thấp PMOS truyền được: $\approx \lvert V_{tp}(V_{BS}) \rvert$ | $V_{BS} = V_{DD} - V_{out}$ |
| Cổng truyền (TG) | NMOS $\parallel$ PMOS, cổng điều khiển ngược pha | Truyền biên độ đầy đủ Rail-to-Rail |
| $R_{TG}(V_{in})$ | Điện trở tương đương theo điện áp vào | $1/(G_n + G_p)$ |
| Tín hiệu không khôi phục | Ngõ ra không được "làm sạch" bởi tầng khuếch đại | Phụ thuộc trở kháng nguồn lái và tải |
| Chồng dẫn | Khoảng thời gian cả hai nhánh MUX cùng dẫn | Do trễ của Inverter tạo $\overline{S}$ |
| `MUX2`, `MUX4` | $6\,\text{T}$; cây 3 `MUX2` $= 18\,\text{T}$ | |

## 4.5 Mô hình và công thức cốt lõi

### A. Weak `'1'` của NMOS (có body effect)
Nút ra lên cao đến khi $V_{GS} = V_{tn}$:
$$V_{out,\max} = V_{DD} - V_{tn}(V_{SB} = V_{out,\max}), \qquad V_{tn}(V) = V_{tn0} + \gamma_n \left( \sqrt{2\phi_F + V} - \sqrt{2\phi_F} \right)$$
Đây là phương trình **điểm cố định** (giải lặp 3–4 bước). Với tham số `[PDK]` của `C5_models.txt`: $V_{out,\max} \approx \mathbf{3{,}79\,\text{V}}$ (`[suy dẫn]`; nếu bỏ body effect sẽ ra $4{,}30\,\text{V}$, sai lệch lớn). Với ví dụ công nghệ $3{,}3\,\text{V}$ ($V_{tn0}=0{,}6\,\text{V}, \gamma=0{,}4\,\text{V}^{1/2}$): $V_{out,\max} \approx 2{,}34\,\text{V}$, tức sụt gần $1{,}0\,\text{V}$ ($\approx 0{,}96\,\text{V}$). Khi đo SPICE trong cửa sổ hữu hạn, dòng dưới ngưỡng làm nút nhích lên rất chậm nên số đo có thể thấp hơn giá trị điểm cố định một chút `[K]`.

### B. Weak `'0'` của PMOS
Nút ra xuống thấp đến khi $V_{SG} = \lvert V_{tp} \rvert$, với $V_{BS} = V_{DD} - V_{out}$:
$$V_{out,\min} = \lvert V_{tp}(V_{BS} = V_{DD} - V_{out,\min}) \rvert$$
Với tham số `[PDK]`: $V_{out,\min} \approx \mathbf{1{,}42\,\text{V}}$ (`[suy dẫn]`). **Không được bỏ body effect cho PMOS:** Bulk (N-Well) nối $V_{DD}$ còn Source ở $V_{out}$ nên $V_{BS}$ rất lớn khi $V_{out} \to 0$.

### C. Điện trở cổng truyền $R_{TG}(V_{in})$
Trong vùng triode, $G = K'(W/L) V_{ov}$ và $R_{TG} = 1/(G_n + G_p)$.
- Với NMOS $4\lambda_{DR}/2\lambda_{DR}$ ($W/L = 2$) và PMOS $12\lambda_{DR}/2\lambda_{DR}$ ($W/L = 6$): $K'_n \cdot 2 = K'_p \cdot 6 = 240\,\mu\text{A/V}^2$. Trong vùng cả hai cùng dẫn (bỏ body effect):
  $$G_n + G_p = 240\,\mu\text{S} \cdot (V_{DD} - V_{tn0} - \lvert V_{tp0} \rvert) = 840\,\mu\text{S} \implies \mathbf{R_{TG} \approx 1{,}19\,\text{k}\Omega}$$
  (gần phẳng từ $V_{in} \approx 1\,\text{V}$ đến $4\,\text{V}$; ở hai biên $R_{TG} \approx 969\,\Omega$ và $992\,\Omega$).
- **Có body effect (`[PDK]`):** giữa dải đạt khoảng **$\mathbf{1{,}5\text{–}1{,}7\,\text{k}\Omega}$** (`[suy dẫn]`).
- **Lỗi sai phổ biến:** Không dùng $969 \parallel 992 \approx 490\,\Omega$ cho $V_{in} = 2{,}5\,\text{V}$, vì hai giá trị $969\,\Omega$ và $992\,\Omega$ ứng với $V_{GS} = 5{,}0\,\text{V}$, trong khi tại $V_{in} = 2{,}5\,\text{V}$ mỗi kênh chỉ còn $V_{ov} \approx 1{,}7\text{–}1{,}8\,\text{V}$.

### D. `MUX2` và hiện tượng chồng dẫn
$Y = \overline{S} D_0 + S D_1$. `TG0`: NMOS nhận $\overline{S}$, PMOS nhận $S$; `TG1`: NMOS nhận $S$, PMOS nhận $\overline{S}$. Khi $S$ chuyển $0 \to 1$: NMOS của `TG1` mở ngay, nhưng NMOS của `TG0` (nhận $\overline{S}$ từ Inverter) còn mở thêm khoảng $t_{pd,inv}$: cả hai đường $D_0, D_1$ cùng nối vào $Y$. Nếu $D_0 \neq D_1$, xuất hiện dòng ngắn mạch **chạy giữa hai nguồn $D_0$ và $D_1$** (không đi qua $V_{DD}$) và xung nhiễu (glitch) trên $Y$.

### E. Trễ chuỗi và quy luật $O(N^2)$
Mỗi TG có điện trở $R$, mỗi nút có tụ $C$: trễ tại ngõ ra chuỗi $N$ phần tử (mô hình Elmore) là:
$$t_N \approx 0{,}69 \cdot R \cdot C \cdot \frac{N(N+1)}{2}$$
Hệ số $N(N+1)/2 = 1, 3, 6, 10, 15, 21$ cho $N = 1 \dots 6$. Hệ quả: chèn bộ đệm Inverter sau mỗi 2–4 TG.

### F. Số transistor, so sánh với MUX tĩnh & Layout `MUX2`
- `mux2_tg` $= 6\,\text{T}$; `mux4_tg` (cây 3 `MUX2`) $= 18\,\text{T}$; MUX2 tĩnh (`AOI22 + INV + INV`) $= 10\text{–}12\,\text{T}$. So sánh trễ phải dùng **cùng nguồn lái** (`inv_x1`) và **cùng tải**.
- Layout `mux2_tg` (tùy chọn nâng cao): 3 cột Poly (cột `INV`, cột `S`, cột $\overline{S}$), bề rộng tối thiểu cỡ $28\text{–}32\lambda_{DR}$ `[K]`.

![Sơ đồ nguyên lý Cổng truyền CMOS (TG)](../02%20-%20Student%20Workbook/images/tg_schematic.png)

![Sơ đồ nguyên lý MUX 2:1 dùng Cổng truyền](../02%20-%20Student%20Workbook/images/mux2_tg_schematic.png)

![Dien tro R_TG(Vin) va tre chuoi Elmore O(N^2)](images/lt04_tg_rtg_mux2.png)

## 4.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| $V_{\max}$ (NMOS), $V_{\min}$ (PMOS) | `.tran` + `.meas MAX/MIN` **trong cửa sổ đúng pha** | $\approx 3{,}79\,\text{V}$; $\approx 1{,}42\,\text{V}$ (`[suy dẫn]`) | Pha đầu `V_out = 0 V` nên `MIN` toàn cục trả về `0` (`FROM=35n TO=55n`) |
| $R_{TG}(V_{in})$ | Quét `.dc` với $\Delta V$ nhỏ ($10\,\text{mV}$); $R = \Delta V / I$ | Phẳng cỡ $1{,}5\text{–}1{,}7\,\text{k}\Omega$ | Ngược dấu $\Delta V$ hoặc quên body effect |
| $t_{pd}(D_0 \to Y)$, $(D_1 \to Y)$, $(S \to Y)$ | `.tran` + `.meas` | $t_{pd}(S \to Y)$ lớn hơn | **`S` phải chuyển lúc $D_0 \neq D_1$** |
| Chồng dẫn | `S` chuyển khi $D_0 = 5\,\text{V}, D_1 = 0$ | Glitch trên `Y`; dòng giữa $D_0$ và $D_1$ | Đo `I(Vd0)` / `I(Vd1)`, không đo `I(Vdd)` |
| Chuỗi $N$ TG | Ghép nối tiếp $N = 1 \dots 6$ | $t(N) \propto N(N+1)/2$ | Quên tụ nút trung gian |

## 4.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "TG truyền mức đầy đủ nên không cần đệm" | Biên độ đủ, nhưng trễ phụ thuộc nguồn lái và chuỗi $N$ TG tăng theo $O(N^2)$ |
| "Weak `'1'` $= V_{DD} - V_{tn0}$" | Phải dùng $V_{tn}(V_{SB})$ có body effect |
| "PMOS không có body effect" | Có: N-Well nối $V_{DD}$ nên $V_{BS} = V_{DD} - V_{out}$ |
| "$R_{TG}$ phẳng hoàn toàn như hằng số" | Chỉ phẳng gần đúng; body effect làm đỉnh tăng ở giữa dải |
| "Không có tranh chấp vì hai TG bù pha" | Có khoảng chồng dẫn $\approx t_{pd,inv}$ do trễ Inverter tạo $\overline{S}$ |

## 4.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) NMOS truyền `0` tốt / `1` yếu; PMOS ngược lại (3 phút); (2) Ghép TG và $R_{TG}$ phẳng (2 phút); (3) `MUX2`, tín hiệu chọn, chồng dẫn (2 phút); (4) Trễ chuỗi $O(N^2)$ và vị trí chèn đệm (3 phút).

**Câu hỏi vấn đáp:**
1. *Vì sao Weak `'1'` thấp hơn $V_{DD} - V_{tn0}$?* — Do $V_{SB} = V_{out} > 0$ làm tăng $V_{tn}$.
2. *Vì sao $R_{TG}$ gần phẳng?* — Khi một kênh yếu đi thì kênh kia mạnh lên; với $K_n = K_p$, tổng độ dẫn gần không đổi.
3. *Vì sao chuỗi $N$ TG chậm theo $N^2$?* — Mỗi nút phải nạp qua toàn bộ điện trở phía trước; tổng Elmore là $N(N+1)/2$.
4. *Khi $S$ chuyển, trường hợp nào gây dòng ngắn mạch giữa $D_0$ và $D_1$?* — Khi $D_0 \neq D_1$ trong khoảng chồng dẫn của $\overline{S}$.
5. *Vì sao substrate của PMOS TG nối $V_{DD}$ thay vì nối Source?* — Hai đầu TG dao động $0 \to V_{DD}$; nối Bulk vào một đầu sẽ phân cực thuận tiếp giáp $p$-$n$ khi đầu kia xuống thấp hơn.

**Tiêu chí đạt:** Đo đúng $V_{\max}, V_{\min}$; vẽ đồ thị $R_{TG}(V_{in})$; `MUX2`/`MUX4` đúng chức năng; có ca đo $t_{pd}(S \to Y)$ hợp lệ và nhận xét về chồng dẫn.

## 4.9 Liên hệ và tài liệu đọc
- Lab 5 dùng TG làm khóa chốt; Lab 6 dùng TG làm `XOR` và `MUX` trong `TG Adder`; Lab 10 dùng `mux4_tg`. Tài liệu: Rabaey et al. (Pass-Transistor Logic); Weste & Harris.

## 4.10 Việc giảng viên phải xác nhận trước buổi dạy
- [x] $\gamma_n = 0{,}40, \gamma_p = 0{,}50, 2\phi_F = 0{,}70$ trong `C5_models.txt` (`[PDK]`, đã thống nhất với Lab 8).
- [ ] Giá trị $V_{\max}, V_{\min}$ và đường cong $R_{TG}(V_{in})$ thực đo trên LTspice (`[K]`).
- [ ] Mức glitch và đỉnh dòng `I(Vd0)`/`I(Vd1)` khi chồng dẫn (`[K]`).
- [ ] Chiều cao ô và số cột Poly thực nếu dạy thêm phần Layout `mux2_tg` (`[K]`).

---

# CHƯƠNG 5. MẠCH TUẦN TỰ: D-LATCH VÀ D-FLIP-FLOP MASTER–SLAVE

## 5.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) giải thích vì sao hai inverter ghép vòng cho hai trạng thái bền; (2) phân biệt Latch (nhạy mức) và Flip-flop (nhạy sườn); (3) đo $t_{c-q}, t_{setup}, t_{hold}$ bằng phương pháp đúng; (4) tính điều kiện chu kỳ nhỏ nhất của đường thanh ghi–thanh ghi; (5) hiểu metastability và cách phòng.
- **Kiến thức cần có:** Lab 1 (`inv_x1`), Lab 4 (`tg_gate`).
- **Sản phẩm dùng lại:** `dlatch_x1` (`10 T`), `dff_ms_x1` (`22 T`) và số đo $t_{c-q}, t_{setup}, t_{hold}$ cho Lab 10.

## 5.2 Giới thiệu chung

Mạch **tuần tự** có bộ nhớ: ngõ ra phụ thuộc cả đầu vào hiện tại lẫn trạng thái trước. Phần tử nhớ cơ bản là một **vòng hồi tiếp dương** gồm hai inverter: tại điểm $V_M$ độ lợi vòng lớn hơn 1 nên điểm cân bằng này không ổn định, còn hai trạng thái ($Q = 0, Q = 1$) ổn định. **Latch** cho dữ liệu đi qua khi xung nhịp ở mức hoạt động (trong suốt) và giữ khi ở mức còn lại. **Flip-flop master–slave** ghép hai latch đối pha để chỉ **lấy mẫu tại một sườn** xung nhịp.

## 5.3 Ý nghĩa thực tiễn và ứng dụng

- **Thiết kế đồng bộ:** Gần như mọi vi mạch số hiện đại dùng hệ đồng bộ dựa trên flip-flop; chu kỳ xung nhịp tối thiểu bị giới hạn bởi $t_{c-q}$ và $t_{setup}$.
- **Phân tích thời gian tĩnh (STA):** Các giá trị $t_{c-q}, t_{setup}, t_{hold}$ của cell trong thư viện đến từ đúng phép đo của bài này; vi phạm setup sửa bằng giảm trễ logic hoặc tăng $T_{clk}$; vi phạm hold sửa bằng chèn trễ (buffer).
- **Phân phối xung nhịp và độ lệch (skew):** Skew làm hẹp ngân sách setup và tăng nguy cơ vi phạm hold.
- **Giao tiếp miền xung nhịp bất đồng bộ (CDC):** Metastability là lỗi có xác suất thực; bộ đồng bộ hai flip-flop là cách phòng tiêu chuẩn.

## 5.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| Bistable | Phần tử có hai trạng thái bền | Hai inverter ghép vòng |
| Latch (D) | Trong suốt khi `clk = 1`, chốt khi `clk = 0` | Nhạy mức (level-sensitive) |
| Flip-flop (D, sườn dương) | Lấy mẫu tại sườn lên `CLK` | Master–slave (edge-triggered) |
| $t_{c-q}$ | Từ sườn `CLK` (50%) đến `Q` (50%) | `LH` và `HL` khác nhau |
| $t_{setup}$ | `D` phải ổn định **trước** sườn `CLK` tối thiểu bao lâu | Tiêu chí quy ước: đẩy trễ +10% của $t_{c-q}$ |
| $t_{hold}$ | `D` phải ổn định **sau** sườn `CLK` tối thiểu bao lâu | Đo bằng ngưỡng nhị phân ($\tau \ge 0$) |
| Skew | Độ lệch thời điểm xung nhịp giữa hai FF (hoặc giữa `CLK` và $\overline{\text{CLK}}$) | |
| Metastability | Nút lưu giữ lơ lửng quanh $V_M$ quá lâu | Thời gian giải quyết không bị chặn trên |

## 5.5 Mô hình và công thức cốt lõi

### A. D-Latch TG (`dlatch_x1`, `10 T`)
Ngõ vào `D` qua `TG1` vào nút `X`; `X -> I1 -> Qb -> I2 -> Q`; vòng hồi tiếp `X <- TG2 <- I3 <- Qb`. `TG1` mở khi `clk = 1` (trong suốt), `TG2` mở khi `clk = 0` (chốt).
- **Vì sao `I3` không cần "yếu":** Do `TG1` và `TG2` dẫn ở hai pha ngược nhau, ở trạng thái xác lập **không có tranh chấp** giữa đường ghi và đường giữ. Nếu thiết kế **bỏ `TG2`** (kiểu inverter yếu), đường ghi phải thắng `I3`: với `I3` dùng NMOS $4\lambda_{DR}/2\lambda_{DR}$ ($R \approx 969\,\Omega$) và `TG1` $R_{TG} \approx 1{,}19\,\text{k}\Omega$, ta có $V_X = 5 \cdot 969 / (969 + 1190) \approx 2{,}24\,\text{V} < V_M \approx 2{,}45\,\text{V}$ (không ghi chắc `'1'` được); muốn thắng phải kéo dài kênh `I3` ($L = 4\lambda_{DR} \implies R \approx 1{,}94\,\text{k}\Omega \implies V_X \approx 3{,}10\,\text{V}$) `[suy dẫn]`.

### B. Flip-flop Master–Slave sườn dương (`dff_ms_x1`, `22 T`)
Master trong suốt khi `CLK = 0`; Slave trong suốt khi `CLK = 1`. Mỗi latch `10 T` (`TG1, TG2`: `4 T`; `I1, I2, I3`: `6 T`); thêm Inverter tạo `CLK_n` (`2 T`): **Tổng `DFF = 22 T`**. Pin: `d, clk, q, vdd, gnd`.

### C. Chồng dẫn xung nhịp và $t_{hold}$
`CLK_n` trễ một inverter so với `CLK`. Khi `CLK` lên: PMOS của `TG` master (nhận `CLK`) đóng ngay, nhưng NMOS (nhận `CLK_n`) còn mở một khoảng $\approx t_{pd,inv}$, trong khi slave bắt đầu mở. Dữ liệu đổi trong khoảng đó có thể lọt qua. Vì vậy **$t_{hold} \approx t_{pd}(\text{X\_CLK\_INV})$** (cỡ $30\text{–}40\,\text{ps}$ `[suy dẫn; K]`).

### D. Định nghĩa phép đo & Chuỗi kích thích đúng (`Ex5.2`–`Ex5.4`)
- **Kiểm tra `Ex5.2` (X14):** Để đo $t_{pd(D \to Q)}$ của `dlatch_x1`, sườn `D` phải rơi vào pha trong suốt (`clk = 5V`). Với `Vclk PULSE(0 5 20n ... 20n 40n)` (`clk = 1` ở `[20n..40n]`, `[60n..80n]`), phải đặt `Vd PULSE(0 5 30n 0.1n 0.1n 40n 80n)` để `D` lên ở $30\,\text{ns}$ và xuống ở $\approx 70\,\text{ns}$ (cả hai đều nằm trong pha trong suốt!).
- **$t_{setup}$ (`Ex5.4`):** Quét `.step param dt` và tìm điểm $t_{c-q} = 1{,}10 \times t_{c-q,nom}$ (đo riêng `D` lên và `D` xuống).
- **$t_{hold}$ (`Ex5.4`):** `D` ổn định dài ở giá trị A trước sườn `CLK` ($20\,\text{ns}$), sau đó đổi sang B tại $\tau = \Delta t_{hold} \ge 0$ (quét `0 -> 100 ps`, **không quét âm** để tránh lẫn sang ranh giới $t_{setup}$).

### E. Ràng buộc hệ thống & Metastability
- **Setup:** $T_{clk} \ge t_{c-q} + t_{logic} + t_{setup} + t_{skew}$. **Hold:** $t_{c-q,\min} + t_{logic,\min} \ge t_{hold} + t_{skew}$.
- Với số liệu `[suy dẫn]`: $t_{c-q} \approx 144\,\text{ps}$, $t_{setup} \approx 76\,\text{ps}$ (chặn trên lý tưởng khi $t_{logic}=0$ là $T_{\min} \approx 220\,\text{ps}$). Đường $t_{c-q}$ thực tế có thể không đi qua `X_CLK_INV` vì NMOS của `TG` slave nhận `CLK` trực tiếp `[K]`.
- **Metastability:** Xác suất lỗi trung bình giữa các sự cố:
  $$\text{MTBF} = \frac{e^{t_r / \tau_{reg}}}{T_w \cdot f_{clk} \cdot f_{data}}$$
  Tăng thời gian chờ $t_r$ (dùng bộ đồng bộ 2 flip-flop) làm MTBF tăng theo hàm mũ.

![Sơ đồ nguyên lý D-Latch](../02%20-%20Student%20Workbook/images/dlatch_schematic.png)

![Sơ đồ nguyên lý D-Flip-Flop Master-Slave](../02%20-%20Student%20Workbook/images/dff_ms_schematic.png)

![Cua so dinh thoi DFF va duong cong push-out 10% xac dinh t_setup](images/lt05_dff_timing_metastability.png)

## 5.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng Latch/DFF (`Ex5.2`) | `.tran`, kiểm `Q` theo `CLK, D` | `Q` theo `D` khi trong suốt; giữ khi chốt | Sườn `D` sai pha (`TD=10n` rơi vào `clk=0`); quên `.ic` |
| $t_{pd}(D \to Q)$ của Latch (`Ex5.2`) | `Vd TD=30n` nằm trong `clk=5V` | Tổng `TG + I1 + I2` | Sườn `D` ở pha chốt đo thành khoảng tới sườn `CLK` |
| $t_{c-q}$ (`Ex5.4`) | `TRIG V(clk)` `TARG V(q)` + `.ic` | Cỡ $130\text{–}160\,\text{ps}$ (`[suy dẫn; K]`) | `RISE=1` nhặt nhầm sườn nếu `Q` không đổi |
| $t_{setup}$ (`Ex5.4`) | `.step dt`; đồ thị $t_{c-q}(\Delta t)$ | Knee tại $+10$% | $\Delta t$ giữa hai mốc 50%; `D` lên/xuống khác nhau |
| $t_{hold}$ (`Ex5.4`) | `.step dt_h 0 100p 5p`; `FIND V(q) AT=25n` | Dương, cỡ trễ Inverter (`[K]`) | Quét $\tau$ âm làm lẫn sang setup |
| Metastability (`Ex5.4`) | $\Delta t$ rất sát biên | `Q` trôi quanh $V_M$ rồi rơi về `0`/`5V` | Không kết luận từ một lần chạy rời |

## 5.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "Master–slave loại bỏ hoàn toàn race" | Giảm race; vẫn còn khoảng chồng dẫn quyết định $t_{hold}$ |
| "Latch và flip-flop như nhau" | Latch nhạy mức (trong suốt cả pha); FF nhạy sườn |
| "$t_{setup}$ là hằng số cố định" | Phụ thuộc tiêu chí (+10%), thời gian sườn `D`, và tải `Q` |
| "$f_{\max} = 1/(t_{c-q} + t_{setup})$" | Chỉ là chặn trên lý tưởng; thiếu $t_{logic}$ và $t_{skew}$ |

## 5.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Hai inverter vòng $\to$ hai trạng thái bền (2 phút); (2) Latch trong suốt/chốt, vai trò `TG1` và `TG2` (3 phút); (3) Master–slave và chồng dẫn `CLK`/`CLK_n` (2 phút); (4) $t_{setup}, t_{hold}, t_{c-q}$ và ràng buộc chu kỳ (3 phút).

**Câu hỏi vấn đáp:**
1. *Vì sao `TG2` giúp `I3` không cần yếu?* — Vì `TG1` và `TG2` không dẫn cùng lúc ở trạng thái xác lập.
2. *$t_{hold}$ bắt nguồn từ đâu trong DFF này?* — Từ trễ của Inverter tạo `CLK_n`.
3. *Làm sao biết một phép đo là setup hay hold?* — Dựa vào thời điểm đổi của `D`: đổi trước sườn `CLK` (setup) hay đổi sau sườn `CLK` (hold).
4. *Vì sao không nên quét hold từ giá trị âm?* — Vì khi `D` đổi trước sườn `CLK`, phép đo chuyển sang bài toán setup.
5. *Làm gì khi tín hiệu vào bất đồng bộ?* — Dùng bộ đồng bộ 2 flip-flop để tăng thời gian giải quyết $t_r$.

**Tiêu chí đạt:** Latch/DFF đúng chức năng; đo đủ $t_{c-q}$ (`LH`/`HL`), $t_{setup}$ (hai hướng `D`), $t_{hold}$ (ngưỡng $\ge 0$, dấu) kèm giải thích phương pháp.

## 5.9 Liên hệ và tài liệu đọc
- Lab 10 dùng `dff_ms_x1` làm thanh ghi kết quả và cờ; ngân sách thời gian dựa trực tiếp vào số đo bài này. Tài liệu: Weste & Harris; Rabaey et al. (Sequential Logic).

## 5.10 Việc giảng viên phải xác nhận trước buổi dạy
- [x] Chuỗi `PULSE` của `Ex5.2` (`Vd TD=30n`) đã kiểm bằng `python scripts/verify_pulse_sequences.py`.
- [ ] Số đo $t_{c-q}$ (`LH/HL`), $t_{setup}$ (`D` lên/xuống), $t_{hold}$ ($\tau \ge 0$) thực tế bằng SPICE; ảnh hưởng của `X_CLK_INV` (`inv_x1` vs `inv_x2`) lên $t_{hold}$ (`[K]`).
- [ ] Nút nào cần `.ic` trong LTspice để tránh trạng thái đầu bất định (`[K]`).
- [ ] `tg_gate` dựng sẵn đúng kích thước nếu Lab 4 không dạy riêng (`[K]`).
