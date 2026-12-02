# LÝ THUYẾT DÀNH CHO GIẢNG VIÊN — LAB 0 VÀ LAB 1

> **Nhãn số liệu:** **`[PDK]`** trích trực tiếp từ [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt); **`[suy dẫn]`** tính tay theo mô hình bậc hai; **`[K]`** cần giảng viên xác nhận bằng chạy thực tế trên LTspice/Electric.  
> **Tham số chuẩn C5N (`[PDK]`):** $V_{DD} = 5{,}0\,\text{V}$; $V_{tn0} = 0{,}70\,\text{V}$; $\lvert V_{tp0} \rvert = 0{,}80\,\text{V}$; $K'_n = 120\,\mu\text{A/V}^2$; $K'_p = 40\,\mu\text{A/V}^2$; $\gamma_n = 0{,}40\,\text{V}^{1/2}$; $\gamma_p = 0{,}50\,\text{V}^{1/2}$; $2\phi_F = 0{,}70\,\text{V}$; $T_{ox} = 9{,}5\,\text{nm}$; $\lambda_{DR} = 0{,}30\,\mu\text{m}$; $L_{\min} = 2\lambda_{DR} = 0{,}60\,\mu\text{m}$.

---

# CHƯƠNG 0. MÔ PHỎNG SPICE VÀ MẠCH RC CƠ SỞ

## 0.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) chạy được bốn chế độ phân tích `.op`, `.dc`, `.tran`, `.ac` và đọc đúng kết quả; (2) dùng `.param`, `.step`, `.meas`; (3) có thói quen **dự đoán trước, đo sau**; (4) hiểu $RC$ là mô hình trễ nền của mọi mạch số; (5) biết nhận ra lỗi cấu hình thường gặp (thiếu nút đất, nhầm tiền tố đơn vị, bước thời gian `dTmax`, tham số `TD` trong `PULSE`).
- **Kiến thức cần có:** định luật Ohm, Kirchhoff, đáp ứng bậc của mạch RC (môn Mạch điện).
- **Vai trò trong chuỗi:** các phép đo $t_{pd}, t_r, f_c$ và thói quen so sánh *"lý thuyết – SPICE – giải thích sai lệch"* của Lab 0 được dùng lại ở mọi bài sau.

## 0.2 Giới thiệu chung

**SPICE** (Simulation Program with Integrated Circuit Emphasis) là chương trình mô phỏng mạch ra đời tại Đại học California, Berkeley, và là nền của hầu hết bộ mô phỏng mạch hiện nay (LTspice, HSPICE, Spectre ở mức khái niệm tương tự). Chương trình thực hiện 4 bước:

1. **Lập hệ phương trình nút** (phân tích nút cải tiến, MNA): mỗi nút một phương trình dòng điện theo định luật Kirchhoff; ẩn là điện áp nút và dòng qua nguồn áp.
2. **Giải bằng lặp** khi có phần tử phi tuyến (Newton–Raphson): tuyến tính hóa quanh điểm hiện tại, giải, lặp đến hội tụ.
3. **Tích phân thời gian** cho phân tích quá độ bằng phương pháp ngầm (Euler lùi, hình thang, Gear) với **bước thời gian thích ứng**.
4. **Phân tích AC** bằng tuyến tính hóa quanh điểm làm việc DC rồi giải hệ phức theo từng tần số.

| Chế độ | Câu hỏi trả lời | Kết quả |
| :--- | :--- | :--- |
| `.op` | Điện áp, dòng ở trạng thái xác lập DC | Bảng giá trị |
| `.dc` | Đại lượng ra thay đổi thế nào khi quét một nguồn | Đường cong (VTC, $I$–$V$) |
| `.tran` | Dạng sóng theo thời gian | Trễ, thời gian lên/xuống |
| `.ac` | Đáp ứng tần số tuyến tính hóa | Biên độ, pha (Bode) |

## 0.3 Ý nghĩa thực tiễn và ứng dụng

- **Giảm rủi ro trước khi chế tạo.** Một lỗi thiết kế phát hiện sau khi chế tạo thường buộc làm lại bộ mặt nạ (respin), chi phí và thời gian lớn hơn nhiều so với mô phỏng.
- **Mô phỏng SPICE là chuẩn tham chiếu (golden) của ngành.** Mô hình thu gọn, phân tích thời gian tĩnh (STA) và bảng đặc trưng cell đều được hiệu chuẩn và kiểm chứng bằng SPICE.
- **Đặc trưng hóa thư viện tế bào:** mỗi cell được mô phỏng hàng nghìn lần theo các điều kiện tải, thời gian sườn vào, nhiệt độ, điện áp, góc công nghệ (PVT) để tạo bảng trễ và công suất. Kỹ thuật `.step`, `.meas` của Lab 0 là dạng thu nhỏ của quy trình này.
- **RC là mô hình trễ nền.** Trễ cổng CMOS $\approx$ điện trở kéo $\times$ điện dung tải; trễ dây dẫn cũng là $RC$ phân bố. Hiểu RC là hiểu cơ sở của Elmore (Lab 1, 2, 4), Logical Effort (Lab 3) và định thời (Lab 5, 10).
- **Kỹ năng nghề nghiệp:** viết netlist, tham số hóa, tự động hóa đo đạc bằng `.meas`/`.step` được dùng hàng ngày trong thiết kế mạch.

## 0.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| Nút (node), nút đất `0` | Điểm nối; điện thế tham chiếu | Mọi nút cần đường DC tới đất, nếu không là "nút lơ lửng" |
| Netlist, directive | Mô tả mạch bằng văn bản; lệnh bắt đầu bằng `.` | |
| Điểm làm việc DC | Nghiệm xác lập, điểm xuất phát của `.tran` và `.ac` | |
| `.param`, `{ }` | Tham số, biểu thức tham số | Quên `{ }` là lỗi thường gặp |
| `.step` | Lặp mô phỏng theo tham số | Mỗi giá trị là một lần chạy đầy đủ |
| `.meas` | Đo tự động từ dạng sóng (mốc, cực trị, tích phân) | Cần mốc, sườn, cửa sổ rõ ràng |
| `PULSE(V1 V2 TD Tr Tf Ton Per)` | Nguồn xung vuông; `TD` là độ trễ khởi phát ban đầu | Đặt sai `TD` làm đảo pha/thứ tự trạng thái (bẫy xuyên suốt Lab 3, 5, 6, 7) |
| Bước in (`Tprint`) và bước tối đa (`dTmax`) | `Tprint` điều khiển dữ liệu ghi; `dTmax` giới hạn bước tích phân | **Không đồng nhất với nhau** `[K: mặc định dTmax của LTspice]` |
| Tiền tố `m`, `Meg`, `f`, `F` | `m` = $10^{-3}$; `Meg` = $10^6$; `f` = $10^{-15}$ | `10M` là 10 milli, không phải 10 mega; `1F` trong SPICE là 1 femto |
| Quy ước dòng | Dòng dương đi vào chân dương của phần tử | Dòng nạp tụ có thể ra "âm" tùy thứ tự nút |

## 0.5 Mô hình và công thức cốt lõi

- **Phân áp (`Ex0.1`):**
  $$V_{out} = V_{in} \cdot \frac{R_2}{R_1 + R_2}, \qquad I = \frac{V_{in}}{R_1 + R_2}$$
  Là ca kiểm tra `.op` và `.dc` đầu tiên; đồ thị $V_{out}$ theo $V_{in}$ là đường thẳng có hệ số góc $R_2 / (R_1 + R_2)$.

- **Đáp ứng bậc của RC (`Ex0.2`, nguồn nhảy từ $0$ lên $V$, tụ ban đầu rỗng):**
  - $v_C(t) = V \cdot (1 - e^{-t/\tau})$ với $\tau = RC$; dòng $i(t) = (V/R) \cdot e^{-t/\tau}$ (dòng đỉnh $V/R$ ngay sau bước).
  - Trễ 50%: $t_{50} = \tau \ln 2 \approx 0{,}693\tau$.
  - Thời gian sườn tăng (10%–90%): $t_{10\text{–}90} = \tau \ln 9 \approx 2{,}197\tau$.
  - Xả đối xứng: $v_C(t') = v_C(T_{on}) \cdot e^{-t'/\tau}$.
  - Khi xung chỉ rộng $T_{on}$ hữu hạn, tụ **chưa nạp đầy**: $v_C(T_{on}) = V(1 - e^{-T_{on}/\tau})$. Với $T_{on} = 5\tau$, còn thiếu $e^{-5} \approx 0{,}67$%; hệ quả: đỉnh dòng xả nhỏ hơn đỉnh dòng nạp khoảng $0{,}67$% *(đây là đáp án cho `Ex0.2` Câu hỏi 4 — sinh viên phải tự tính $v_C(T_{on})$ trước rồi mới suy dòng xả)*.

- **Đáp ứng tần số (`Ex0.3`, RC thông thấp):**
  $$H(j\omega) = \frac{1}{1 + j\omega\tau}, \qquad |H(j\omega)| = \frac{1}{\sqrt{1 + (\omega\tau)^2}}, \qquad f_c = \frac{1}{2\pi\tau}$$
  Tại $f_c$, biên độ đạt $-3\,\text{dB}$ và pha bằng $-45^\circ$; độ dốc suy hao phía trên $f_c$ là $-20\,\text{dB/decade}$.

- **Liên hệ miền thời gian – tần số:**
  $$t_{10\text{–}90} \cdot f_c = \frac{\ln 9}{2\pi} \approx 0{,}35$$
  Là phép kiểm chéo giữa hai phép đo độc lập (`.tran` và `.ac`); nếu sinh viên đo ra sai lệch nhiều thì một trong hai cấu hình sai.

- **Tỉ lệ trễ (`Ex0.4`):** $t_{pd} \propto R \cdot C$. Khi `.step` giá trị $R$, độ dốc $t_{pd}$ theo $R$ bằng $C \ln 2$ (ví dụ với $C = 5\,\text{nF}$, độ dốc là $3{,}466\,\mu\text{s}/\text{k}\Omega$).

- **Tích phân số và bước thời gian:** Phương pháp hình thang có độ chính xác bậc hai theo bước; `dTmax` nên nhỏ hơn $\tau$ nhiều lần (ví dụ $\tau/100 \text{–} \tau/1000$). Chỉ kiểm chứng bằng hai bước khác nhau mới biết sai số thật `[K: chạy dTmax = 0,1 µs, 1 µs, 20 µs, 100 µs để lập bảng sai số]`.

![Sơ đồ mạch nạp xả RC chuẩn Lab 0](../02%20-%20Student%20Workbook/images/rc_charge_discharge_schematic.png)

![Tham số PULSE, đáp ứng quá độ RC và biểu đồ Bode](images/lt00_pulse_bode.png)

## 0.6 Từ mô hình đến phép đo

| Đại lượng | Lệnh / Phương pháp | Kỳ vọng định tính | Bẫy |
| :--- | :--- | :--- | :--- |
| $V_{out}, I$ của phân áp (`Ex0.1`) | `.op` | Khớp công thức tới 4–5 chữ số | Quên nút đất `0` |
| Đường $V_{out}(V_{in})$ (`Ex0.1`) | `.dc` | Tuyến tính, độ dốc $R_2/(R_1+R_2)$ | Quét sai nguồn |
| $t_{pd}, t_r, t_f$ của RC (`Ex0.2`) | `.tran` + `.meas TRIG/TARG` | $t_{pd} \approx 0{,}693\tau$, $t_r \approx 2{,}197\tau$ | `dTmax` lớn; nhầm mốc 50% hoặc 10%–90% |
| Đỉnh dòng nạp/xả (`Ex0.2`) | `.meas MAX` trên `I(C1)` | Nạp $\approx V/R$; xả nhỏ hơn nếu $T_{on}$ hữu hạn | Dấu dòng phụ thuộc thứ tự nút |
| $f_c$, pha tại $f_c$ (`Ex0.3`) | `.ac` + `.meas … WHEN` | $f_c = 1/(2\pi\tau)$, pha $-45^\circ$ | Cú pháp `.meas AC … WHEN` `[K]` |
| Thay đổi theo $R$ (`Ex0.4`) | `.step param` | $t_{pd}$ tuyến tính theo $R$ | Quên dấu `{R}` |
| Ghép model C5N (`Ex0.5`) | `.op` + `.include C5_models.txt` | Đọc được $I_D$ của NMOS `N` | Đặt sai vị trí `C5_models.txt` |

## 0.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "Mô phỏng là thực tế" | Nhấn mạnh: mô phỏng chỉ đúng trong phạm vi mô hình; nguồn lý tưởng, không ký sinh, không nhiễu |
| "Số đo trùng lý thuyết nghĩa là đúng" | Sai lệch $\approx 0$ ở mạch tuyến tính là hợp lý; điều cần học là **sai lệch xuất hiện ở đâu** (từ Lab 1 trở đi) |
| "Dòng nạp phải dương" | Dấu phụ thuộc quy ước nút; kiểm chứng bằng đổi thứ tự hai chân tụ |
| "Thiếu nút đất không sao" | Gây lỗi ma trận suy biến / nút lơ lửng; dùng làm bài thử lỗi có chủ đích |
| "Nhập `10M` là 10 mega" | Trong SPICE là 10 milli; phải dùng `10Meg` |
| `.meas` thất bại (`FAILED`) | Thường do mốc không bị vượt qua, cửa sổ sai hoặc quên `TD` trong `PULSE`; kiểm dạng sóng trước |

## 0.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) 2 phút: tại sao mô phỏng trước khi chế tạo; (2) 3 phút: vẽ mạch RC, dẫn ra $t_{50} = \tau\ln 2$ và $f_c$; (3) 3 phút: giải thích `.tran`, `.ac`, `.meas`, `.step` và ý nghĩa `TD` trong `PULSE`; (4) 2 phút: ba bẫy (nút đất, đơn vị `m/Meg`, bước thời gian `dTmax`).

**Câu hỏi vấn đáp (có ý trả lời):**
1. *Tại sao $t_{pd} = 0{,}69 RC$ chứ không phải $RC$?* — Vì ngưỡng 50%: $e^{-t/\tau} = 0{,}5 \implies t = \tau\ln 2 \approx 0{,}693\tau$.
2. *Nếu nhân đôi $C$, $t_{pd}$ và $f_c$ thay đổi thế nào?* — $t_{pd}$ nhân đôi; $f_c$ giảm một nửa.
3. *Xóa cọc đất `0` thì chuyện gì xảy ra?* — Không có điểm tham chiếu/đường DC: ma trận suy biến hoặc cảnh báo nút lơ lửng.
4. *Với $T_{on} = 3\tau$, tụ nạp được bao nhiêu và dòng xả đỉnh ra sao?* — $v_C = V(1 - e^{-3}) \approx 95$% của $V$; dòng xả đỉnh $\approx 0{,}95\,V/R$.
5. *Vì sao phải đặt `dTmax` nhỏ hơn $\tau$ nhiều lần?* — Để sai số tích phân nhỏ hơn sai số cần đo; nếu quá lớn thì trễ và đỉnh dòng sai lệch.

**Tiêu chí đạt:** chạy được cả 5 bài (`Ex0.1`–`Ex0.5`); `.meas` hoạt động; có bảng *"lý thuyết – SPICE – sai lệch"* kèm nhận xét nguyên nhân sai lệch.

## 0.9 Liên hệ và tài liệu đọc

- Lab 1 dùng ngay `.meas`, `.step`, đọc $I$–$V$ của MOSFET và `.include C5_models.txt`; Lab 3 dùng hồi quy trễ theo tải.
- Tài liệu: chương mô phỏng mạch và mô hình linh kiện trong giáo trình chính; tài liệu hướng dẫn LTspice (cú pháp `.meas`, `.step`, `.tran`).

## 0.10 Việc giảng viên phải xác nhận trước buổi dạy

- [x] Tệp [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt) có `LEVEL = 3`, tên model `N` và `P` (`[PDK]`).
- [ ] Mặc định `dTmax` của bản LTspice trên máy phòng lab; bảng sai số với `dTmax` = `0,1 µs`, `1 µs`, `20 µs`, `100 µs` (`[K]`).
- [ ] Cú pháp `.meas AC … WHEN` chạy thông trên bản LTspice đang dùng (`[K]`).
- [ ] Giá trị $I_D$ thực đo của NMOS $1{,}2/0{,}6\,\mu\text{m}$ tại $V_{GS} = V_{DS} = 5\,\text{V}$ (`Ex0.5`) so với công thức bậc hai (`[K]`).

---

# CHƯƠNG 1. ĐẶC TÍNH MOSFET VÀ INVERTER CMOS

## 1.1 Mục đích sư phạm và vị trí

- **Sinh viên mang ra khỏi bài:** (1) đọc và trích xuất tham số từ đặc tuyến $I$–$V$; (2) giải thích hình dạng VTC của inverter và vì sao tỉ số $W_p/W_n \approx 3$; (3) tính và đo $V_M$, lề nhiễu, $t_{pHL}, t_{pLH}$ và so với $0{,}69 \cdot R_{on} \cdot C_L$; (4) vẽ Stick Diagram và hiểu quy trình layout cơ bản (N-Well, tap, luật $\lambda_{DR}$, phòng chống latch-up) cùng ý nghĩa DRC/NCC/PEX; (5) tạo cell chuẩn `inv_x1` làm nền cho mọi bài sau.
- **Kiến thức cần có:** Lab 0; cấu tạo MOSFET, hoạt động bán dẫn cơ bản.
- **Sản phẩm dùng lại:** `inv_x1` (schematic, icon, layout), số đo $t_{pd}$ ở nhiều $C_L$ làm **mốc chuẩn hóa** cho Lab 2, 3, 5, 6, 10.

## 1.2 Giới thiệu chung

**MOSFET** hoạt động như một khóa điều khiển bằng điện áp cổng: khi $\lvert V_{GS} \rvert$ vượt ngưỡng, kênh dẫn hình thành giữa source và drain. **CMOS** ghép NMOS (kéo xuống) và PMOS (kéo lên) theo nguyên tắc bù: ở mỗi trạng thái logic ổn định chỉ một phía dẫn, nên **gần như không có dòng tĩnh từ nguồn xuống đất**. **Inverter** là cấu trúc nhỏ nhất thể hiện toàn bộ ý tưởng này và là phần tử cơ sở: mọi cổng tổ hợp phức tạp đều có thể xem là inverter được khái quát hóa.

## 1.3 Ý nghĩa thực tiễn và ứng dụng

- **Inverter là cell nền của thư viện chuẩn**, đồng thời là bộ đệm (buffer), phần tử của cây xung nhịp và tầng lái tải lớn.
- **$V_M$ và lề nhiễu** quyết định khả năng chống nhiễu của một liên kết logic; thiết kế bất đối xứng (low-skew/high-skew) là công cụ tối ưu có chủ đích (dùng ở Lab 7).
- **Trễ inverter dưới các tải khác nhau** là cơ sở của đặc trưng hóa cell, của Logical Effort (Lab 3) và của chỉ số FO4 (trễ inverter lái tải bằng bốn inverter giống nó).
- **Layout và luật thiết kế:** hiểu vì sao có luật (độ phân giải in quang khắc, tách lớp, chống latch-up) là cầu nối giữa sơ đồ mạch và chế tạo chip.
- **DRC, LVS (NCC), PEX** là ba cổng kiểm chứng bắt buộc trước khi gửi chế tạo (tape-out); Lab 1 là lần đầu sinh viên thực hành cả ba.

## 1.4 Khái niệm và thuật ngữ

| Thuật ngữ | Định nghĩa | Lưu ý |
| :--- | :--- | :--- |
| $V_{th}$ ($V_t$) | Điện áp cổng–nguồn để bắt đầu có kênh dẫn mạnh | Phụ thuộc $V_{SB}$ (body effect) |
| $K' = \mu C_{ox}$ | Hệ số độ dẫn truyền bản chất | $K'_n / K'_p = 120 / 40 = 3$ (`[PDK]`) |
| $W/L$ | Tỉ số hình học kênh dẫn | Điều khiển khả năng dẫn dòng |
| Triode / Bão hòa | Hai vùng làm việc chính | Ranh giới $V_{DS} = V_{GS} - V_t$ (mô hình bậc hai) |
| $\lambda_{CLM}$ | Hệ số điều chế chiều dài kênh ($\text{V}^{-1}$) | Không nhầm với $\lambda_{DR}$ |
| $\lambda_{DR}$ | Đơn vị lưới thiết kế ($0{,}30\,\mu\text{m}$) | $L_{\min} = 2\lambda_{DR} = 0{,}60\,\mu\text{m}$ |
| $V_M$ | Điện áp vào tại $V_{out} = V_{in}$ | Ngưỡng chuyển mạch của inverter |
| $V_{IL}, V_{IH}$ | Điện áp vào tại điểm độ dốc VTC bằng $-1$ | |
| $NM_L, NM_H$ | Lề nhiễu mức thấp / cao | $NM_L = V_{IL} - V_{OL}$; $NM_H = V_{OH} - V_{IH}$ |
| $t_{pHL}, t_{pLH}$ | Trễ truyền lan (mốc 50% – 50%) | |
| $R_{on}$ | Điện trở dẫn tương đương | Xấp xỉ triode sâu |
| N-Well, Tap | Giếng $n$ chứa PMOS; tiếp xúc nối giếng/đế vào nguồn | `N+ tap` lên `VDD`, `P+ tap` xuống `GND` |
| Latch-up | Dòng lớn tự duy trì do thyristor ký sinh $p$-$n$-$p$-$n$ | Phòng bằng tap và vòng bảo vệ |

## 1.5 Mô hình và công thức cốt lõi

### A. MOSFET bậc hai & hiệu ứng kênh ngắn trong C5N
- **Cutoff:** $V_{GS} \le V_t \implies I_D \approx 0$.
- **Triode ($V_{DS} < V_{ov}$, với $V_{ov} = V_{GS} - V_t$):**
  $$I_D = K' \frac{W}{L} \left( V_{ov} V_{DS} - \frac{V_{DS}^2}{2} \right)$$
- **Bão hòa ($V_{DS} \ge V_{ov}$):**
  $$I_D = \frac{1}{2} K' \frac{W}{L} V_{ov}^2 (1 + \lambda_{CLM} V_{DS})$$
- **Body effect:** $V_t = V_{t0} + \gamma \left( \sqrt{2\phi_F + V_{SB}} - \sqrt{2\phi_F} \right)$ với $\gamma_n = 0{,}40\,\text{V}^{1/2}$, $\gamma_p = 0{,}50\,\text{V}^{1/2}$, $2\phi_F = 0{,}70\,\text{V}$ (`[PDK]`).
- **Hiệu ứng kênh ngắn ở $L = 0{,}60\,\mu\text{m}$:** Trong [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt) (`LEVEL = 3`), các tham số `VMAX = 1.0E5`, `THETA = 0.05/0.10`, `KAPPA = 0.10/0.20` mô tả **bão hòa vận tốc** và **suy giảm độ linh động** theo trường dọc, làm dòng đo thực tế nhỏ hơn mô hình bậc hai và đường $\sqrt{I_D}$ theo $V_{GS}$ không còn là đường thẳng lý tưởng.

### B. Trích xuất tham số từ phép đo (`Ex1.1`)
- **Trích xuất $V_t$:** Hai phương pháp cho kết quả hơi khác nhau: (i) ngoại suy tuyến tính $I_D$–$V_{GS}$ ở $V_{DS} = 0{,}1\,\text{V}$; (ii) ngoại suy $\sqrt{I_D}$ ở bão hòa. Do bão hòa vận tốc, (ii) lệch khỏi `VTO` (`0,70 V` / `-0,80 V`).
- **Trích xuất $\lambda_{CLM}$:** Với $I = I_0 (1 + \lambda_{CLM} V_{DS})$:
  $$\lambda_{CLM} = \frac{I_2 - I_1}{I_1 V_2 - I_2 V_1}$$
  **Điều kiện bắt buộc:** Hai điểm $(V_1, I_1)$ và $(V_2, I_2)$ phải **cùng nằm trong vùng bão hòa** ($V_{DS} \ge V_{GS} - V_t$). Ở $V_{GS} = 5\,\text{V}$, ta có $V_{ov} = 4{,}3\,\text{V}$ nên $V_{DS} = 3\,\text{V}$ vẫn đang ở vùng Triode! Vì vậy phải chọn $V_{GS} = 3\,\text{V}$ ($V_{ov} = 2{,}3\,\text{V}$) với $V_{DS} = 3\,\text{V}$ và $5\,\text{V}$. Công thức gần đúng $\lambda \approx \Delta I / (I_1 \Delta V)$ sẽ bị thiên thấp: $\lambda' = \lambda / (1 + \lambda V_1)$ (`[suy dẫn]`: với $\lambda = 0{,}05, V_1 = 3\,\text{V}$ thì sai thấp $13$%).

![Đặc tuyến I-V NMOS và vùng đo đúng cho lambda_CLM](images/lt01_mosfet_iv_clm.png)

### C. Đặc tuyến VTC và Lề nhiễu của Inverter (`Ex1.2`)
Khi quét $V_{in}$ từ $0 \to V_{DD}$, mạch đi qua 5 vùng: (A) NMOS tắt, PMOS triode, $V_{out} = V_{DD}$; (B) NMOS bão hòa, PMOS triode; (C) cả hai bão hòa, độ lợi cực đại quanh $V_M$; (D) NMOS triode, PMOS bão hòa; (E) PMOS tắt, $V_{out} \approx 0$.
- **Điểm chuyển mạch $V_M$** (giả định cả hai bão hòa, bỏ qua $\lambda_{CLM}$):
  $$V_M = \frac{V_{tn} + r (V_{DD} - \lvert V_{tp} \rvert)}{1 + r}, \qquad r = \sqrt{\frac{k_p}{k_n}}, \qquad k = K' \frac{W}{L}$$
- Với `inv_x1` ($W_p/W_n = 12\lambda_{DR} / 4\lambda_{DR} = 3$) và $K'_n / K'_p = 3 \implies r = 1$:
  $$V_M = \frac{0{,}70 + 4{,}20}{2} = \mathbf{2{,}45\,\text{V}} \quad \text{[suy dẫn]}$$
  Để đạt đúng $V_M = 2{,}50\,\text{V}$ cần $(W/L)_p / (W/L)_n \approx 3{,}36$ (`[suy dẫn]`).
- **Lề nhiễu ($NM_L, NM_H$):** Xác định $V_{IL}, V_{IH}$ tại điểm $dV_{out}/dV_{in} = -1$. Với mô hình bậc hai ($\lambda_{CLM} = 0$): $V_{IL} \approx 2{,}01\,\text{V}$, $V_{IH} \approx 2{,}89\,\text{V} \implies NM_L \approx 2{,}01\,\text{V}$, $NM_H \approx 2{,}11\,\text{V}$ (`[suy dẫn]`).

![Đặc tuyến VTC 5 vùng, VM và lề nhiễu](images/lt01_inverter_vtc_nm.png)

### D. Điện trở dẫn $R_{on}$ và Trễ truyền lan (`Ex1.3`)
- **Điện trở dẫn triode sâu ($V_{GS} = V_{DD}$):** $R_{on} \approx \left[ K' \frac{W}{L} (V_{DD} - V_t) \right]^{-1}$.
  - NMOS $4\lambda_{DR}/2\lambda_{DR}$: $R_{on,n} \approx \mathbf{969\,\Omega}$ (`[suy dẫn]`).
  - PMOS $12\lambda_{DR}/2\lambda_{DR}$: $R_{on,p} \approx \mathbf{992\,\Omega}$ (`[suy dẫn]`).
- **Mô hình RC tại $C_L = 50\,\text{fF}$:**
  $t_{pHL} \approx 0{,}69 \cdot R_{on,n} \cdot C_L \approx 33{,}4\,\text{ps}$; $t_{pLH} \approx 0{,}69 \cdot R_{on,p} \cdot C_L \approx 34{,}2\,\text{ps}$; trung bình $t_{pd} \approx \mathbf{33{,}8\,\text{ps}}$ (`[suy dẫn]`).
- **Vì sao số đo SPICE thường lớn hơn ($1{,}5\text{–}1{,}8\times$):** điện trở kênh không hằng định trong quá trình chuyển mạch (transistor khởi đầu ở bão hòa với dòng hữu hạn), thời gian sườn vào hữu hạn, bão hòa vận tốc và điện dung khuếch tán nội. Mô hình thực dụng: $t_{pd} = t_0 + k \cdot C_L$ ($t_0$ là trễ nội không tải).

### E. Điện dung ngõ vào `C_in(INV_X1)`
Từ `[PDK]` ($T_{ox} = 9{,}5\,\text{nm}$, $C_{GSO} = C_{GDO} = 0{,}20\,\text{fF}/\mu\text{m}$):
$$C_{ox} = \frac{\varepsilon_{ox}}{T_{ox}} \approx 3{,}635\,\text{fF}/\mu\text{m}^2$$
Với `inv_x1` ($W_n = 1{,}2\,\mu\text{m}, W_p = 3{,}6\,\mu\text{m}, L = 0{,}6\,\mu\text{m}$):
$$C_{in}(\text{INV\_X1}) = C_{ox} L (W_n + W_p) + 2 C_{GSO} (W_n + W_p) \approx 10{,}47 + 0{,}96 \approx \mathbf{11{,}43\,\text{fF}} \quad \text{[suy dẫn]}$$
Giá trị $11{,}4\,\text{fF}$ này được dùng thống nhất làm đơn vị tải chuẩn ở Lab 3, 6, 9, 10.

### F. Đường đi Euler, Stick Diagram, Luật $\lambda_{DR}$ & Latch-up (`P4`, `Ex1.4`)
- **Stick Diagram `inv_x1`:** Dùng quy ước màu lớp SCMOS: Poly (đỏ) chạy dọc làm Gate chung nối $P$ và $N$; N-diff (xanh lá) và P-diff (vàng/nâu trong N-Well) chạy ngang; Metal1 (xanh dương) tạo hai ray `VDD`/`GND` (rộng $\ge 6\lambda_{DR}$) và nối hai cực Drain thành ngõ ra `Out`. Chiều cao ô chuẩn $H_{cell} = 40\lambda_{DR}$ (áp dụng cho các cell có $W_p \le 12\lambda_{DR}$).
- **Latch-up:** Cấu trúc ký sinh $p$-$n$-$p$-$n$ giữa `P+` (PMOS) / `N-Well` / `P-Sub` / `N+` (NMOS) tạo thành thyristor ký sinh. Khi có dòng nhiễu làm sụt áp qua điện trở giếng $R_{well}$ hoặc đế $R_{sub}$ đủ bật tiếp giáp $B$–$E$, thyristor dẫn chốt gây ngắn mạch `VDD`–`GND`. Phòng ngừa bằng đặt `N+ tap` nối `VDD` trong N-Well và `P+ tap` nối `GND` trên đế để hạ thấp $R_{well}, R_{sub}$.
- **DRC / NCC (LVS) / PEX:** DRC kiểm luật hình học $\lambda_{DR}$; NCC so khớp netlist trích từ layout với schematic; PEX trích xuất diện tích/chu vi khuếch tán (`AS, AD, PS, PD`) và tụ ký sinh dây nối để mô phỏng hậu kiểm (Post-layout).

![Mặt cắt ngang chống Latch-up và Stick Diagram inv_x1](images/lt01_latchup_stick.png)

## 1.6 Từ mô hình đến phép đo

| Đại lượng | Phương pháp | Kỳ vọng | Bẫy |
| :--- | :--- | :--- | :--- |
| $I$–$V$ NMOS/PMOS (`Ex1.1`) | `.dc` hai biến ($V_{DS}, V_{GS}$) | Triode $\to$ bão hòa, dòng tăng theo $V_{GS}$ | PMOS: dấu điện áp và nối Source lên `VDD` |
| $V_t$ (`Ex1.1`) | Hai phương pháp ngoại suy | Gần `0,70 V` / `-0,80 V` | Chọn sai $V_{DS}$; ảnh hưởng bão hòa vận tốc |
| $\lambda_{CLM}$ (`Ex1.1`) | Công thức chính xác tại $V_{GS} = 3\,\text{V}$ | Giá trị nhỏ, dương | Chọn điểm chưa vào bão hòa ($V_{GS}=5\text{V}, V_{DS}=3\text{V}$) |
| VTC, $V_M$ (`Ex1.2`) | `.dc` $V_{in} = 0 \to 5\,\text{V}$, bước $2\,\text{mV}$ | $V_M \approx 2{,}3\text{–}2{,}5\,\text{V}$ `[K]` | Quên dòng gọi cell `X1 in out vdd 0 inv_x1` trong netlist |
| Lề nhiễu (`Ex1.2`) | `d(V(out))/d(V(in)) = -1` | $NM_L, NM_H$ cỡ $2\,\text{V}$ `[suy dẫn]` | Đạo hàm số bị nhiễu nếu bước quét quá thô |
| $t_{pHL}, t_{pLH}, t_r, t_f$ (`Ex1.3`) | `.tran` + `.meas` với `{0.5*Vdd}` | Lớn hơn $0{,}69 \cdot R_{on} \cdot C_L$ | Bước tối đa lớn; sườn vào quá chậm |
| Phụ thuộc $C_L$ (`Ex1.3`) | `.step param CL` | Gần tuyến tính theo $C_L$ | $C_L$ nhỏ hơn $C_{in}$ làm trễ nội $t_0$ chiếm ưu thế |
| DRC, NCC (`Ex1.4`) | Electric VLSI | 0 lỗi DRC; `MATCH` | Chuỗi thông báo cần xác nhận đúng bản 9.07 `[K]` |

## 1.7 Giới hạn, sai số, hiểu lầm thường gặp

| Hiểu lầm | Cách xử lý |
| :--- | :--- |
| "Mô hình bậc hai là đúng ở công nghệ $0{,}5\,\mu\text{m}$" | Chỉ là xấp xỉ bậc nhất; bão hòa vận tốc (`LEVEL = 3`) cho dòng và $V_M$ khác bậc hai |
| "$V_M$ bắt buộc phải đúng $2{,}50\,\text{V}$" | Lưới $\lambda_{DR}$ chỉ cho tỉ số rời rạc ($12/4 = 3$ cho $2{,}45\,\text{V}$); lệch vài chục mV là bình thường |
| "$t_{pd}$ đo phải bằng $0{,}69 \cdot R_{on} \cdot C_L$" | Số đo thường lớn hơn; yêu cầu sinh viên giải thích hướng và nguyên nhân sai lệch |
| "Tăng $W_p$ luôn làm mạch nhanh hơn" | Tăng $W_p$ làm tăng cả $C_{in}$ của tầng, gây nặng tải cho tầng trước (xem Lab 3) |
| "DRC sạch nghĩa là mạch đúng" | DRC chỉ kiểm hình học; LVS (NCC) mới kiểm đúng kết nối mạch |
| Nhầm $\lambda_{CLM}$ và $\lambda_{DR}$ | Bắt buộc dùng hai ký hiệu tách biệt ($\lambda_{CLM}$ vs $\lambda_{DR}$) |

## 1.8 Gợi ý giảng dạy

**Kịch bản 10 phút:** (1) Khóa điều khiển điện áp và ý tưởng CMOS không dòng tĩnh (2 phút); (2) Vẽ VTC 5 vùng, chỉ $V_M$ và lề nhiễu (3 phút); (3) Dẫn công thức $V_M$, hỏi *"vì sao $W_p/W_n \approx 3$"* (2 phút); (4) Trễ $= R_{on} C_L$, vì sao SPICE chậm hơn (2 phút); (5) Giới thiệu Stick Diagram, DRC/LVS/PEX (1 phút).

**Câu hỏi vấn đáp:**
1. *Tại sao $W_p \approx 3 W_n$ mà không bằng nhau?* — Độ linh động lỗ trống nhỏ hơn điện tử $\approx 3$ lần ($K'_n/K'_p = 120/40 = 3$); bù để dòng kéo lên $\approx$ dòng kéo xuống.
2. *Nếu $W_p = W_n$ thì $V_M$ dịch về phía nào?* — Dịch về phía thấp hơn (`[suy dẫn]`: $\approx 1{,}98\,\text{V}$); PMOS yếu hơn nên NMOS thắng sớm hơn.
3. *Vì sao đo $\lambda_{CLM}$ ở $V_{GS} = 5\,\text{V}, V_{DS} = 3\,\text{V}$ là sai?* — Chưa vào vùng bão hòa vì $V_{DS} = 3\,\text{V} < V_{ov} = 4{,}3\,\text{V}$.
4. *Latch-up là gì và tap giúp thế nào?* — Thyristor ký sinh $p$-$n$-$p$-$n$; tap hạ điện trở giếng/đế ($R_{well}, R_{sub}$) nên khó đạt điện áp kích tiếp giáp.
5. *Sau PEX, trễ tăng hay giảm? Vì sao?* — Tăng, do bổ sung điện dung khuếch tán (`AS, AD, PS, PD`) và điện dung/điện trở dây nối.

**Tiêu chí đạt:** đặc tuyến đầy đủ; $V_t$ và $\lambda_{CLM}$ trích xuất đúng phương pháp; $V_M$ và $NM$ đo và so sánh dự đoán; 3 giá trị trễ theo 3 mức tải; `inv_x1{lay}` đạt 0 lỗi DRC.

## 1.9 Liên hệ và tài liệu đọc

- Lab 2 mở rộng sang nhiều ngõ vào (`NAND2`, `NOR2`); Lab 3 tổng quát hóa thành Logical Effort; Lab 5 dùng `inv_x1` làm lõi của latch.
- Tài liệu: Weste & Harris (chương lý thuyết MOS và chương trễ); Rabaey et al. (chương linh kiện và chương CMOS Inverter); tài liệu luật SCMOS của MOSIS.

## 1.10 Việc giảng viên phải xác nhận trước buổi dạy

- [x] `LEVEL = 3`, `VTO = 0.70/-0.80`, `KP = 120/40`, `TOX = 9.5E-9`, `GAMMA = 0.40/0.50`, `PHI = 0.70`, `VMAX = 1.0E5`, `THETA = 0.05/0.10`, `KAPPA = 0.10/0.20` trong [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt) (`[PDK]`).
- [ ] $V_M, V_{IL}, V_{IH}, NM$ thực đo của `inv_x1` bằng SPICE để làm ngưỡng đối chuẩn (`[K]`).
- [ ] $t_{pHL}, t_{pLH}, t_r, t_f$ thực đo ở $C_L = 10, 50, 100\,\text{fF}$ và hệ số tỉ lệ số đo / lý thuyết (`[K]`).
- [ ] Luật $\lambda_{DR}$ trên Electric 9.07: bề rộng Active tối thiểu, khoảng cách Poly–contact; chuỗi thông báo thật của DRC và NCC (`[K]`).
- [ ] Xác nhận chiều cao ô chuẩn $40\lambda_{DR}$ chứa đủ ray $6\lambda_{DR}$, N-Well và tap cho `inv_x1` (`[K]`).
