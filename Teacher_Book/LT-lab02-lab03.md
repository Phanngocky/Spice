# LÝ THUYẾT DÀNH CHO GIẢNG VIÊN — LAB 2 VÀ LAB 3

> **Nhãn số liệu:** **`[PDK]`** trích từ [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt); **`[suy dẫn]`** tính tay theo mô hình bậc hai; **`[K]`** cần giảng viên xác nhận bằng chạy thực tế trên LTspice/Electric.  
> **Tham số chuẩn (`[PDK]`/`[suy dẫn]`):** $V_{DD} = 5{,}0\,\text{V}$; `INV_X1`: $W_n = 4\lambda_{DR}, W_p = 12\lambda_{DR}, L = 2\lambda_{DR} = 0{,}60\,\mu\text{m}$; $R_{on,n0} \approx 969\,\Omega$, $R_{on,p0} \approx 992\,\Omega$; $C_{in}(\text{INV\_X1}) \approx 11{,}43\,\text{fF}$.

---

# CHƯƠNG 2. CỔNG LOGIC TĨNH NAND2 VÀ NOR2

## 2.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) xây dựng PUN/PDN từ hàm logic bằng quy tắc đối ngẫu; (2) định cỡ theo **trường hợp xấu nhất** để đạt cùng sức kéo với inverter chuẩn; (3) giải thích vì sao trễ phụ thuộc vector đầu vào (nút nội, body effect); (4) đo trễ 3 ca và so sánh với dự đoán; (5) hiểu so sánh NAND/NOR **có điều kiện** ($\Sigma W$, $C_{in}$, không phải trễ tại $C_L$ cố định).
- **Kiến thức cần có:** Lab 1 ($R_{on}, V_M, t_{pd}$, `inv_x1` và số đo chuẩn).
- **Sản phẩm dùng lại:** `nand2_x1`, `nor2_x1`, bảng $\Sigma W$ và $C_{in}$ cho Lab 3, 6, 9, 10.

## 2.2 Giới thiệu chung

**Cổng tĩnh CMOS tổ hợp** gồm hai mạng bù: **PDN** (NMOS, nối ngõ ra xuống đất) và **PUN** (PMOS, nối ngõ ra lên $V_{DD}$). Hàm ra $F = \overline{f}$, trong đó PDN thực hiện $f$: **nối tiếp = AND, song song = OR**; PUN là **mạng đối ngẫu** (nối tiếp $\leftrightarrow$ song song) với PMOS. Ở mọi tổ hợp đầu vào hợp lệ có đúng một mạng dẫn: ngõ ra được kéo mạnh về $V_{DD}$ hoặc `GND`, **không có dòng tĩnh** và biên độ đầy đủ. Với `NAND2`: PDN nối tiếp, PUN song song; với `NOR2`: PDN song song, PUN nối tiếp.

## 2.3 Ý nghĩa thực tiễn và ứng dụng

- **NAND và NOR là hai cổng tổ hợp cơ sở** (cổng phổ quát); thư viện tế bào chuẩn chứa chúng ở nhiều mức sức kéo (`X1`, `X2`, `X4`…), và công cụ tổng hợp ánh xạ logic lên chúng (*technology mapping*).
- **Ưu thế của NAND trong quy trình PMOS yếu:** do $K'_n \approx 3 K'_p$, mạng PMOS nối tiếp (`NOR`) cần rất rộng để đạt cùng sức kéo; `NAND` chỉ đặt chuỗi nối tiếp ở NMOS (mạnh hơn). Kết quả: cùng sức kéo, `NAND` có $\Sigma W$ và $C_{in}$ nhỏ hơn.
- **Cân nhắc đầu vào đến muộn:** việc gán tín hiệu quan trọng vào chân gần ngõ ra (hoặc chân có $C_{in}$ nhỏ) là kỹ thuật **hoán đổi chân (pin swapping)** trong tối ưu thời gian ở khâu đặt và đi dây.
- **Hiểu hành vi theo vector** là cơ sở của đặc trưng hóa cell: một cell có nhiều "cung" trễ ($A \to Y$, $B \to Y$) và nhiều điều kiện ngõ vào phụ.
- **Layout cổng nhiều ngõ vào** giới thiệu chia sẻ khuếch tán (diffusion sharing) và đường đi Euler — nền tảng của layout standard cell.

## 2.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| PUN, PDN | Mạng kéo lên (PMOS), kéo xuống (NMOS) | Phải bù nhau |
| Đối ngẫu | Hoán đổi nối tiếp / song song | Cơ sở xây dựng PUN từ PDN |
| Trường hợp xấu nhất | Điều kiện có $R_{eq}$ lớn nhất | Dùng để định cỡ cổng |
| Sức kéo (drive strength) | $1/R_{eq}$ khi chuyển mức | So với `INV_X1` |
| $\Sigma W$ | Tổng bề rộng kênh toàn cổng | Đại diện diện tích / điện dung |
| $C_{in}$ (một chân) | Tổng bề rộng cổng nối vào chân $\times C_{ox} L$ (+ phủ) | |
| Nút nội ($X_n, X_p$) | Nút giữa hai transistor nối tiếp | Có điện dung ký sinh $C_{int}$ |
| Đường đi Euler | Đường đi qua mỗi cạnh đồ thị đúng một lần | Cơ sở chia sẻ khuếch tán |

## 2.5 Mô hình và công thức cốt lõi

### A. Định cỡ cùng sức kéo
Cơ sở: `INV_X1` ($W_n = 4\lambda_{DR}, W_p = 12\lambda_{DR}$). Quy tắc: transistor nằm trong đường dẫn xấu nhất có $k$ phần tử nối tiếp được nhân bề rộng $\times k$ để $R_{eq}$ của cả chuỗi bằng $R_{on}$ của inverter chuẩn.

| Cổng | $W_n$ mỗi NMOS | $W_p$ mỗi PMOS | $\Sigma W$ | $C_{in}$ một chân (so với `INV_X1` $= 16\lambda_{DR}$) |
| :--- | :---: | :---: | :---: | :---: |
| `NAND2` | $8\lambda_{DR}$ (2 nối tiếp) | $12\lambda_{DR}$ (song song, xấu nhất 1 dẫn) | $2\cdot 8 + 2\cdot 12 = 40\lambda_{DR}$ | $20\lambda_{DR} \to \mathbf{1{,}25\times}$ |
| `NOR2` | $4\lambda_{DR}$ (song song) | $24\lambda_{DR}$ (2 nối tiếp) | $2\cdot 4 + 2\cdot 24 = 56\lambda_{DR}$ (+40%) | $28\lambda_{DR} \to \mathbf{1{,}75\times}$ |

### B. Điện trở và trễ lý thuyết (`[suy dẫn]`, $C_L = 50\,\text{fF}$, $t = 0{,}69 \cdot R \cdot C_L$)
| Cung chuyển mạch | $R_{eq}$ | $t_{pd}$ lý thuyết |
| :--- | :---: | :---: |
| `NAND2` kéo xuống (2 NMOS $8\lambda_{DR}$, xấu nhất) | $2 \times 485 \approx 969\,\Omega$ | $\approx 33{,}4\,\text{ps}$ |
| `NAND2` kéo lên xấu nhất (1 PMOS $12\lambda_{DR}$) | $992\,\Omega$ | $\approx 34{,}2\,\text{ps}$ |
| `NAND2` kéo lên tốt nhất (2 PMOS song song) | $496\,\Omega$ | $\approx 17{,}1\,\text{ps}$ |
| `NOR2` kéo lên xấu nhất (2 PMOS $24\lambda_{DR}$) | $2 \times 496 \approx 992\,\Omega$ | $\approx 34{,}2\,\text{ps}$ |
| `NOR2` kéo xuống xấu nhất (1 NMOS $4\lambda_{DR}$) | $969\,\Omega$ | $\approx 33{,}4\,\text{ps}$ |
| `NOR2` kéo xuống tốt nhất (2 NMOS song song) | $485\,\Omega$ | $\approx 16{,}7\,\text{ps}$ |

**Hệ quả quan trọng:** Ở cùng sức kéo và cùng $C_L$, **$t_{pd,\text{xấu nhất}}$ của `NAND2` và `NOR2` bằng nhau ($\approx 33{,}8\,\text{ps}$)** theo mô hình này. Ưu thế của `NAND` nằm ở **$\Sigma W$ và $C_{in}$ nhỏ hơn** (tầng trước lái nhẹ hơn, diện tích nhỏ hơn), không nằm ở trễ tại $C_L$ cố định. Kiến thức này tránh kết luận sai *"NAND luôn nhanh hơn"*.

### C. Hiệu ứng nút nội ($X_n$)
Trong chuỗi hai NMOS, nút giữa $X_n$ có điện dung $C_{int}$. Khi $X_n$ đã được nạp trước (ví dụ $A = 1, B = 0 \implies X_n$ nạp lên $V_{DD} - V_{tn}(V_{SB})$), việc xả đầu ra phải xả thêm $C_{int}$:
- Mô hình Elmore: $t_{pHL} \approx 0{,}69 \cdot \left[ (R_1 + R_2) C_L + R_2 C_{int} \right]$.
- Với $R_1 = R_2$: mức tăng tương đối $\approx 0{,}5 \cdot C_{int} / C_L$ (`[suy dẫn]`: nếu $C_{int} = 5\,\text{fF}$, tăng $\approx 5$% ở $C_L = 50\,\text{fF}$ và $\approx 25$% ở $C_L = 10\,\text{fF}$; thực tế nhỏ hơn vì $X_n$ chỉ nạp tới $\approx V_{DD} - V_{tn}$).
- **Quy tắc gán chân:** Tín hiệu đến **muộn nhất** nên nối vào transistor **gần ngõ ra** (`NAND`: chân `A`), vì khi nó chuyển, nút nội phía dưới đã được xả bởi tín hiệu đến sớm.
- **Body effect:** Transistor ở trên có Source tại $X_n > 0$ nên $V_{tn}$ tăng, điện trở tăng; đây là nguyên nhân khiến số đo lớn hơn lý thuyết bậc hai.

### D. $V_M$ phụ thuộc vector (`[suy dẫn]`, bỏ qua body effect, $\lambda_{CLM} = 0$)
- `NAND2`, một ngõ vào chuyển (ngõ kia $= 1$): tương đương inverter chuẩn $\implies V_M \approx 2{,}45\,\text{V}$.
- `NAND2`, hai ngõ vào nối chung: 2 PMOS song song mạnh gấp đôi, 2 NMOS nối tiếp yếu một nửa $\implies r = 2 \implies V_M \approx 2{,}75\,\text{V}$.
- `NOR2`, hai ngõ vào nối chung: $r = 0{,}5 \implies V_M \approx 2{,}15\,\text{V}$.

### E. Layout cổng hai ngõ vào
- **Đường đi Euler `NAND2`:** Dải P: `VDD` – `A` – `Out` – `B` – `VDD`; dải N: `Out` – `A` – $X_n$ (không contact) – `B` – `GND`. Cùng thứ tự `A`–`B` cho cả hai dải $\implies$ Poly thẳng xuyên suốt.
- **Khoảng cách Poly–Poly:** Tối thiểu $3\lambda_{DR}$ khi chỉ có khuếch tán chung; khi giữa hai Poly cần đặt một contact (ví dụ nút `Out` giữa hai PMOS) cần khoảng **$6\lambda_{DR}$** (contact $2\lambda_{DR}$ + hai khoảng cách $2\lambda_{DR}$) `[K: luật SCMOS và DRC của Electric]`.
- **Chiều cao ô:** `NAND2` ($W_p = 12\lambda_{DR}$) vừa ô chuẩn $40\lambda_{DR}$; `NOR2` ($W_p = 24\lambda_{DR}$) cần ô mở rộng ($60\lambda_{DR}$) hoặc gập ngón `[K]`.

![Sơ đồ nguyên lý cổng NAND2 chuẩn](../02%20-%20Student%20Workbook/images/nand2_schematic.png)

![Sơ đồ nguyên lý cổng NOR2 chuẩn](../02%20-%20Student%20Workbook/images/nor2_schematic.png)

![Stick Diagram NAND2 theo đường đi Euler và so sánh sizing NAND2 vs NOR2](images/lt02_nand_nor_euler.png)

## 2.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| VTC 1 ngõ và 2 ngõ nối chung | `.dc` quét $V_{in}$ | $V_M$ nhích lên (`NAND`) / xuống (`NOR`) khi nối chung | Ngõ tĩnh phải đặt mức bật (`NAND` = `1`, `NOR` = `0`) |
| $t_{pHL}, t_{pLH}$ 3 ca (`Ex2.2`) | `.tran 0 40n 0 1p` + `.meas` | 2 ca đơn xấu nhất; ca 2 ngõ chuyển nhanh hơn | Ngõ tĩnh sai mức làm đầu ra không đổi |
| Tỉ số $t(\text{1 PMOS}) / t(\text{2 PMOS})$ | So hai ca | Nhỏ hơn 2 | Tải nội, sườn vào hữu hạn |
| Hiệu ứng nút nội | Ca `A` vs `B` ở 2 mức $C_L$ | Rõ hơn ở $C_L$ nhỏ | Cần `dTmax` nhỏ (`1 ps`) |
| $\Sigma W, C_{in}$ | Đếm theo schematic | `NAND2` $40\lambda/20\lambda$; `NOR2` $56\lambda/28\lambda$ | Nhầm đơn vị $\mu\text{m}$ và $\lambda_{DR}$ |

## 2.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "NAND luôn nhanh hơn NOR" | Chỉ đúng khi so cùng diện tích hoặc cùng $C_{in}$; ở cùng sức kéo và cùng $C_L$, trễ xấu nhất bằng nhau |
| "Trễ chỉ phụ thuộc loại cổng" | Còn phụ thuộc vector đầu vào và thứ tự chân (nút nội) |
| "Ngõ vào tĩnh của NOR đặt `1`" | Phải đặt `0` (nếu đặt `1`, ngõ ra luôn bị kéo về `0`) |
| "Hai transistor song song dẫn thì nhanh gấp đôi" | Tải nội và sườn vào làm tỉ số thực tế nhỏ hơn 2 |

## 2.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Dựng PUN/PDN từ hàm (2 phút); (2) Quy tắc $\times k$ theo trường hợp xấu nhất và bảng $\Sigma W, C_{in}$ (3 phút); (3) Bảng trễ cho thấy hai cổng bằng nhau, chỉ ra ưu thế thật của `NAND` (2 phút); (4) Hiệu ứng nút nội (2 phút); (5) Đường đi Euler và khoảng cách Poly $6\lambda_{DR}$ (1 phút).

**Câu hỏi vấn đáp:**
1. *Vì sao `NOR2` có $W_p = 24\lambda_{DR}$ còn `NAND2` chỉ $W_p = 12\lambda_{DR}$?* — `NOR2` có 2 PMOS nối tiếp, PMOS yếu hơn NMOS; cần $\times 2$ để giữ sức kéo chuẩn.
2. *Hai cổng có trễ xấu nhất bằng nhau thì `NAND` hơn ở điểm nào?* — $\Sigma W$ và $C_{in}$ nhỏ hơn: tầng trước lái nhẹ hơn, diện tích nhỏ hơn.
3. *Nên nối tín hiệu đến muộn vào chân `A` hay `B` của `NAND2` (`A` gần ngõ ra)?* — Chân `A`, vì nút nội đã xả trước.
4. *Vì sao hiệu ứng nút nội rõ hơn khi $C_L$ nhỏ?* — Tỉ số $C_{int}/C_L$ lớn hơn.
5. *Vì sao khoảng cách giữa hai Poly cần $\approx 6\lambda_{DR}$ ở PMOS của `NAND2`?* — Vì giữa chúng có contact của nút `Out`.

**Tiêu chí đạt:** Schematic đúng chức năng; 3 ca đo trễ cho `NAND2` và `NOR2`; bảng $\Sigma W, C_{in}$ tự điền; có giải thích đúng cho chênh lệch giữa số đo và lý thuyết.

## 2.9 Liên hệ và tài liệu đọc
- Lab 3 tổng quát hóa thành $g, p$; Lab 6, 9 dùng `NAND`/`NOR` làm khối PG. Tài liệu: Weste & Harris (chương thiết kế mạch tổ hợp); Rabaey (chương cổng tĩnh CMOS).

## 2.10 Việc giảng viên phải xác nhận trước buổi dạy
- [ ] $t_{pHL}, t_{pLH}$ 3 ca, 2 mức $C_L$, cả `NAND2` và `NOR2`; hệ số số đo / lý thuyết (`[K]`).
- [ ] $V_M$ 1 ngõ và 2 ngõ nối chung cho cả hai cổng (`[K]`).
- [ ] $C_{int}$ thực và mức tăng trễ do nút nội ở hai mức $C_L$ (`[K]`).
- [ ] Khoảng cách Poly–Poly có contact theo DRC; chiều cao ô cần cho `NOR2` (`[K]`).

---

# CHƯƠNG 3. CỔNG PHỨC HỢP VÀ LOGICAL EFFORT

## 3.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) hiện thực hàm AND-OR-INVERT trong một tầng; (2) định nghĩa và đo $g, p$; (3) dùng $d = g \cdot h + p$ và công thức đường truyền để chọn số tầng và kích thước đệm; (4) layout `AOI21` theo đường đi Euler.
- **Kiến thức cần có:** Lab 1, 2 ($R_{on}$, sức kéo, $C_{in}$).
- **Sản phẩm dùng lại:** `aoi21_x1`, $\tau_{LE}$ và $p_{inv}$ đo được, phương pháp chuỗi đệm cho Lab 6, 9, 10.

## 3.2 Giới thiệu chung

**Cổng phức hợp** (`AOI`, `OAI`) hiện thực hàm nhiều mức logic trong **một** tầng CMOS, ví dụ $Y = \overline{A \cdot B + C}$. So với ghép từ cổng đơn, cổng phức hợp tiết kiệm transistor và giảm số tầng trễ, nhưng làm chuỗi nối tiếp dài hơn.  
**Logical Effort (LE)** là phương pháp bậc nhất để ước lượng trễ và định cỡ: trễ chuẩn hóa của một cổng là:
$$d = g \cdot h + p \qquad (\text{đơn vị } \tau_{LE})$$
trong đó $g$ (logical effort) đo mức "khó lái" của cổng so với inverter, $h = C_{out}/C_{in}$ (electrical effort), và $p$ là trễ ký sinh. LE cho phép tối ưu cả đường truyền gồm nhiều cổng bằng công thức đóng.

## 3.3 Ý nghĩa thực tiễn và ứng dụng

- **Lái tải lớn** (cây xung nhịp, bus toàn cục, pad ra): chọn số tầng đệm và hệ số tăng kích thước là bài toán LE kinh điển.
- **Chọn cell và định cỡ trong tổng hợp:** công cụ thực dùng bảng trễ (NLDM/CCS) phụ thuộc thời gian sườn và tải; LE cho trực giác để hiểu, kiểm tra kết quả và ước lượng nhanh trước khi có thư viện.
- **FO4** (trễ inverter lái bốn inverter giống nó) là đơn vị trễ độc lập công nghệ: theo LE, $d = 4 + 1 = 5\tau_{LE}$ khi $p_{inv} = 1$.
- **Hiểu vì sao thư viện có `X1, X2, X4`:** tăng cỡ cell để lái tải lớn nhưng làm tăng $C_{in}$ tầng trước.

## 3.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| $g$ | $C_{in}$ của một chân cổng chia cho $C_{in}$ của inverter **cùng dòng ra** | Khi định cỡ cùng sức kéo: $g = C_{in,gate} / C_{in,inv}$ |
| $h$ | $C_{ra} / C_{in}$ **của chính chân đó** | **Không** dùng $C_{in}$ của inverter |
| $f = g \cdot h$ | Nỗ lực (stage effort) của một tầng | |
| $p$ | Trễ ký sinh (tỉ lệ với tụ khuếch tán nối ngõ ra) | $p_{inv} \approx 1$ (quy ước) |
| $\tau_{LE}$ | Đơn vị trễ; hệ số góc trễ inverter theo $h$ | Đo ở `Ex3.2` |
| $F = G \cdot B \cdot H$ | Nỗ lực đường truyền; $B$ là hệ số rẽ nhánh | |
| $\hat{f} = F^{1/N}$ | Nỗ lực tối ưu mỗi tầng | |
| $\hat{N}$ | Số tầng tối ưu | |
| $\rho$ | $\hat{f}$ tối ưu khi cân bằng $p_{inv}$ | $\rho \approx 3{,}59$ với $p_{inv} = 1$ |

## 3.5 Mô hình và công thức cốt lõi

### A. `AOI21` định cỡ cùng sức kéo
Hàm $Y = \overline{A \cdot B + C}$. PDN: (`A` nối tiếp `B`) song song `C`; PUN: (`A` song song `B`) nối tiếp `C`.
- **Kích thước:** PDN 2 nối tiếp (`A, B`) $\implies$ NMOS `A, B` $= 8\lambda_{DR}$; nhánh `C` đơn $= 4\lambda_{DR}$. PUN: một PMOS của cụm (`A // B`) nối tiếp `PC` $\implies$ 2 nối tiếp $\implies$ mỗi PMOS $= 24\lambda_{DR}$.
- **Logical Effort ($g$):** $C_{in}$ chân `A, B` $= 8 + 24 = 32\lambda_{DR} \implies g_A = g_B = 32/16 = \mathbf{2{,}00}$; chân `C` $= 4 + 24 = 28\lambda_{DR} \implies g_C = 28/16 = \mathbf{1{,}75}$.
- **Trễ ký sinh ($p$):** Bề rộng nối ngõ ra $= PC(24\lambda) + NA(8\lambda) + NC(4\lambda) = 36\lambda_{DR} \implies p = 36/16 = \mathbf{2{,}25}$ (quy ước $p_{inv} = 1$).
- **So sánh với phương án rời (`NAND2 + INV + NOR2`):** `AOI21` $= 6\,\text{T}$ so với $10\,\text{T}$ (**giảm 40% số transistor**); $\Sigma W$: `AOI21` $= 3\cdot 24 + 2\cdot 8 + 4 = 92\lambda_{DR}$ so với $40 + 16 + 56 = 112\lambda_{DR}$ (**giảm $\approx 18$%** $\Sigma W$) `[suy dẫn]`.

### B. `OAI21` (biến thể dùng cho Pre-lab)
Hàm $Y = \overline{(A + B) \cdot C}$: NMOS `A, B, C` đều $8\lambda_{DR}$; PMOS `A, B` $= 24\lambda_{DR}$, PMOS `C` $= 12\lambda_{DR}$; $g_A = g_B = 2{,}00$; $g_C = 1{,}25$; $p = (24 + 12 + 8 + 8)/16 = 3{,}25$ `[suy dẫn]`.

### C. Chuỗi đệm và đường truyền (`§3.5` & `Ex3.3`)
- Tổng trễ chuẩn hóa: $D = N \cdot F^{1/N} + P$ (với $P = \Sigma p$).
- Tối ưu theo $N$ ($\partial D / \partial N = 0$): $\hat{f}(\ln\hat{f} - 1) = p_{inv}$. Với $p_{inv} = 0 \implies \hat{f} = e \approx 2{,}72$; với $p_{inv} = 1 \implies \mathbf{\hat{f} \approx 3{,}59}$ (hệ số thực dụng $\approx 4$, không phải $e$).
- Số tầng tối ưu: $\hat{N} = \ln F / \ln \rho$.
  - **Ví dụ lý thuyết `§3.5` (`lab-03`):** $C_{in}(\text{INV\_X1}) \approx 11{,}4\,\text{fF}$, tải $C_L = 570\,\text{fF} \implies H = 50$. Ta có $\hat{N} = 3$ ($\hat{f} = 3{,}68$, $D(3) = 14{,}05\tau$, giảm 72,5% hay $3{,}63\times$ so với lái trực tiếp $51\tau$) `[suy dẫn]`.
  - **Bài thực hành `Ex3.3` ($C_L = 1{,}0\,\text{pF}$):** Với $C_{in} \approx 11{,}4\,\text{fF} \implies H \approx 87{,}7$. Khi đó $D(3) \approx 16{,}33\tau$ và $D(4) \approx 16{,}25\tau$ (`[suy dẫn]`: $N = 3$ và $N = 4$ gần như phẳng quanh cực tiểu).
  - **Ví dụ Pre-lab ($F = 64$):** $\hat{N} \approx 3{,}25$; $D(3) = 15{,}00\tau < D(4) = 15{,}31\tau \implies$ chọn **$N = 3, \hat{f} = 4$** `[suy dẫn]`.

### D. Đo $g$ và $p$ (`Ex3.2`)
- Định nghĩa $h = C_L / C_{in}$ của **chính chân** đang khảo sát; đo hệ số góc của $t_{pd}(h)$ cho cổng và cho `INV_X1`:
  $$g_{meas} = \frac{\text{Slope}_{\text{cổng}}}{\text{Slope}_{\text{inv}}}, \qquad p_{meas} = \frac{\text{Intercept}_{\text{cổng}}}{\text{Intercept}_{\text{inv}}} \cdot p_{inv}$$
- **Lỗi định nghĩa kinh điển:** Nếu dùng $h' = C_L / C_{in,inv}$ thì $f = g \cdot h = (C_{in,gate}/C_{in,inv}) \cdot (C_L/C_{in,gate}) = h'$: hệ số góc theo $h'$ **bằng nhau và $\approx 1$ cho mọi cổng cùng sức kéo**, khiến sinh viên đo ra $g \approx 1$ thay vì $2$!

### E. Chọn chân và Layout `AOI21` theo đường đi Euler (`Ex3.4`)
- Chân `C` có $C_{in}$ nhỏ hơn $12{,}5$% so với `A, B` và không qua nút nội chuỗi 2 NMOS nên thường ưu tiên cho tín hiệu đến muộn.
- **Euler `AOI21`:** Thứ tự chung **`C – A – B`**: dải N: `[GND] C [Out] A [Xn] B [GND]`; dải P: `[Out] C [Xp] A [VDD] B [Xp]` (nút $X_p$ xuất hiện 2 lần nên cần một đường nối kim loại). PMOS $24\lambda_{DR}$ dùng ô mở rộng ($\approx 60\lambda_{DR}$ `[K]`) hoặc gập ngón $2 \times 12\lambda_{DR}$.

![Sơ đồ nguyên lý cổng phức hợp AOI21](../02%20-%20Student%20Workbook/images/aoi21_schematic.png)

![Sơ đồ chuỗi đệm Inverter lái tải lớn](../02%20-%20Student%20Workbook/images/buffer_chain_schematic.png)

![Hồi quy Logical Effort theo h đúng và tối ưu số tầng chuỗi đệm](images/lt03_aoi21_euler_le.png)

## 3.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| Bảng chân trị 8 trạng thái (`Ex3.1`) | `.tran` + `.meas` cuối mỗi trạng thái | $Y = \overline{A \cdot B + C}$ | **Phải đặt `Va TD=20n, Vb TD=10n, Vc TD=5n` để quét đúng `000 -> 111`** |
| $t_{pd}(C_L)$ của `INV_X1` (`Ex3.2`) | `.step param CL`; hồi quy | Hệ số góc $= \tau_{LE}$, giao điểm $= p_{inv}\tau_{LE}$ | Dải $C_L$ phải lớn hơn $C_{in}$ |
| $t_{pd}(C_L)$ của `AOI21` (`Ex3.2`) | Ca xấu nhất cho từng chân | $g_A \approx g_B > g_C$ | Ca `C` với `A = B = 0` **không** phải xấu nhất (2 PMOS song song) |
| Chuỗi đệm (`Ex3.3`) | So $t_{pd}$ trực tiếp vs chuỗi | Cải thiện lớn | Sườn vào và tầng lái ban đầu |
| DRC, NCC của `AOI21` (`Ex3.4`) | Electric VLSI | 0 lỗi; `MATCH` | Thứ tự Poly `C-A-B`; nối nút $X_p$ |

## 3.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "$g$ đo bằng so sánh trễ ở cùng $C_L$" | Cùng sức kéo và cùng $C_L$ thì trễ xấu nhất như nhau; $g$ thể hiện ở $C_{in}$ |
| "Số tầng càng nhiều càng nhanh" | Có điểm tối ưu $\hat{N}$; thêm tầng sẽ tăng trễ ký sinh |
| "$p$ chỉ phụ thuộc cổng" | Phụ thuộc cách khai báo `AS/AD/PS/PD` trong netlist/layout |
| "LE cho số đo trùng khớp hoàn toàn" | LE là mô hình bậc nhất; số đo lệch do bão hòa vận tốc, ký sinh, sườn vào |
| "Giảm 40% là giảm 40% diện tích" | 40% là số lượng transistor ($6\,\text{T}$ vs $10\,\text{T}$); $\Sigma W$ chỉ giảm $\approx 18$% |

## 3.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) `AOI`/`OAI` và đối ngẫu PDN/PUN (2 phút); (2) Khái niệm $d = g \cdot h + p$ (3 phút); (3) Công thức đường truyền và $\hat{f} \approx 3{,}59$ (3 phút); (4) Cách đo $g$: vì sao $h$ phải tính theo $C_{in}$ của chính chân (2 phút).

**Câu hỏi vấn đáp:**
1. *Vì sao $\hat{f} \approx 3{,}59$ mà không phải $e$?* — Do $p_{inv} = 1$ đẩy điểm tối ưu lên theo phương trình $\hat{f}(\ln\hat{f} - 1) = p_{inv}$.
2. *Với cổng định cỡ cùng sức kéo, vì sao đo theo $C_L / C_{in,inv}$ cho hệ số góc $= 1$?* — Vì $f = C_L / C_{in,inv}$ độc lập với cổng.
3. *Vì sao chân `C` của `AOI21` có $g$ nhỏ hơn?* — Chuỗi nối tiếp ở nhánh NMOS ngắn hơn ($4\lambda_{DR}$ thay vì $8\lambda_{DR}$).
4. *Nếu hệ số tăng cỡ mỗi tầng là 8 thay vì 4 thì sao?* — Ít tầng hơn, $f$ lớn hơn nên chậm hơn tối ưu một chút, nhưng đường cong $D(N)$ phẳng quanh cực tiểu.
5. *`AOI21` có luôn tốt hơn `NAND2 + INV + NOR2` không?* — Phụ thuộc $G, \Sigma p$ và tải (`NAND2+INV+NOR2` có $G = 1{,}25 \cdot 1 \cdot 1{,}75 \approx 2{,}19$, $\Sigma p = 5{,}0$ `[suy dẫn]`).

**Tiêu chí đạt:** Bảng chân trị `000 -> 111` đúng; $g_{meas}, p_{meas}$ cho 3 chân đúng phương pháp; chuỗi đệm so với lái trực tiếp kèm giải thích; layout `aoi21_x1` đạt 0 lỗi DRC và NCC `MATCH`.

## 3.9 Liên hệ và tài liệu đọc
- Lab 6 (`Mirror Adder` là cổng phức hợp lớn), Lab 9 (`CLG` có `AOI` tới 5 chuỗi), Lab 10 (ngân sách thời gian). Tài liệu: Sutherland, Sproull, Harris, *Logical Effort*; Weste & Harris.

## 3.10 Việc giảng viên phải xác nhận trước buổi dạy
- [x] $C_{in}(\text{INV\_X1}) \approx 11{,}43\,\text{fF}$ (`[suy dẫn]` từ `TOX = 9,5 nm` trong `C5_models.txt`); kiểm tra chuỗi `PULSE` bằng `python scripts/verify_pulse_sequences.py`.
- [ ] $\tau_{LE}$ và $p_{inv}$ thực đo; $g_{meas}, p_{meas}$ ba chân `AOI21` (có và không có `AS/AD/PS/PD`) (`[K]`).
- [ ] Số đo chuỗi đệm `Ex3.3` tại $C_L = 1{,}0\,\text{pF}$ ($N=3$ vs $N=4$) (`[K]`).
- [ ] Chiều cao ô cho `AOI21` (không gập vs gập ngón); chuỗi thông báo DRC/NCC thật (`[K]`).
