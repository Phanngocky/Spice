# TÀI LIỆU LÝ THUYẾT DÀNH CHO GIẢNG VIÊN
## Bộ thực hành Thiết kế VLSI (Lab 0 – Lab 10, công nghệ MOSIS SCMOS C5N $0{,}5\,\mu\text{m}$)

**Tệp này:** Phần A (tổng quan, bức tranh chung, cách dùng tài liệu) và Phần Z (tư vấn biên soạn, kiểm soát chất lượng).  
**Các tệp còn lại:** `LT-lab00-lab01.md`, `LT-lab02-lab03.md`, `LT-lab04-lab05.md`, `LT-lab06-lab07.md`, `LT-lab08-lab09-lab10.md`.

> **Đối tượng:** Giảng viên và trợ giảng. Đây **không** phải tài liệu cho sinh viên. Tài liệu chứa đáp án suy dẫn, các lỗi sinh viên thường gặp, câu hỏi vấn đáp kèm ý trả lời, và những điểm cần xác nhận trước khi dạy.  
> **Quy ước độ tin cậy của số liệu trong cả bộ tài liệu:**
> - **`[suy dẫn]`** = tính tay (mô hình bậc hai, hằng số của bộ lab), chưa đo bằng SPICE.
> - **`[K]`** = cần giảng viên chạy LTspice/Electric để xác nhận trước khi dùng làm đáp án hoặc ngưỡng.
> - **`[PDK]`** = đã xác nhận trực tiếp từ tệp [C5_models.txt](../04%20-%20Models_and_Libraries/C5_models.txt).
> - Số không gắn nhãn là định nghĩa, công thức tổng quát hoặc kiến thức nền không phụ thuộc công nghệ.

---

# PHẦN A. TỔNG QUAN

## A1. Vì sao dạy thiết kế ở mức transistor khi thực tế đã có công cụ tự động

Trong sản xuất vi mạch số hiện đại, phần lớn thiết kế được mô tả ở mức RTL, rồi công cụ tổng hợp (synthesis) ánh xạ lên một **thư viện tế bào chuẩn (standard cell library)**, công cụ đặt và đi dây (place and route) tạo layout, và công cụ phân tích thời gian tĩnh (static timing analysis, STA) kiểm tra ràng buộc. Người thiết kế RTL thường không vẽ transistor. Tuy vậy kiến thức mức transistor vẫn quyết định chất lượng của cả dây chuyền, vì:

1. **Thư viện tế bào là sản phẩm của thiết kế mức transistor.** Mỗi cổng (NAND, NOR, AOI, MUX, flip-flop, bộ cộng) trong thư viện được thiết kế, định cỡ, vẽ layout, trích xuất ký sinh và đặc trưng hóa (đo trễ, công suất, setup/hold theo bảng) bằng đúng các kỹ thuật của bộ lab này.
2. **Tiêu chí tổng hợp và thời gian đều bắt nguồn từ vật lý linh kiện.** Bảng trễ phụ thuộc điện dung tải và thời gian sườn vào, ràng buộc setup/hold, hiệu ứng nút nội, lề nhiễu: người chọn kiến trúc và sửa vi phạm thời gian cần hiểu nguồn gốc của chúng.
3. **Các khối đặc biệt không thuộc thư viện chuẩn** (bộ nhớ SRAM, khuếch đại cảm nhận, logic động tốc độ cao, mạch số học tùy biến, mạch I/O) vẫn do kỹ sư thiết kế ở mức transistor.
4. **Gỡ lỗi và kiểm chứng:** khi chip thực không đạt tần số, công suất hoặc độ tin cậy, nguyên nhân thường nằm ở hiệu ứng mức transistor (ký sinh, $IR\text{-drop}$, charge sharing, vi phạm hold).
5. **Tư duy kỹ thuật:** quy trình *"ước lượng bằng tay $\to$ mô phỏng $\to$ đối chiếu $\to$ giải thích sai lệch"* là thói quen nghề nghiệp, không phụ thuộc công cụ.

**Thông điệp cần truyền cho sinh viên ở buổi đầu:** thực hành không nhằm "vẽ được cái cổng", mà nhằm hiểu **vì sao thư viện chuẩn có hình dạng như vậy** và **số liệu trên datasheet của một cell đến từ đâu**.

---

## A2. Bộ lab nằm ở đâu trong dòng thiết kế

```
Ý tưởng/đặc tả ──► RTL ──► Tổng hợp ──► Netlist cổng ──► Đặt và đi dây ──► Layout
                              ▲                                    │
                  Thư viện tế bào chuẩn                          Trích xuất ký sinh
                  (Lab 1–6: thiết kế, định cỡ,                    (PEX, Lab 1/3/10)
                   đặc trưng hóa cell)                                │
                                                          STA, mô phỏng sau layout
                                                                       │
Khối đặc biệt (Lab 7, 8, 9)  ───────────────────────────────►  Kiểm chứng: DRC, LVS
Tích hợp hệ thống (Lab 10)   ───────────────────────────────►  Sign-off ──► Chế tạo
```

- **Lab 0–3:** nền tảng linh kiện và cổng tổ hợp; đặt công cụ đo (SPICE) và trực giác trễ (Elmore, Logical Effort).
- **Lab 4–6:** các cấu trúc mạch đặc trưng (cổng truyền, phần tử nhớ, bộ cộng); khái niệm định thời tuần tự.
- **Lab 7–9:** chủ đề chuyên sâu tùy chọn (logic động, SRAM và khuếch đại cảm nhận, cộng nhanh).
- **Lab 10:** tích hợp cấp hệ thống nhỏ (ALU 4-bit đăng ký ngõ ra, `404 T` RCA / `456 T` CLA, lát cắt 1-bit `88 T`), ngân sách thời gian, kiểm chứng layout (`alu_1b_slice` + DRC + LVS + PEX).

---

## A3. Chuỗi khái niệm và phụ thuộc giữa các bài

| Khái niệm | Giới thiệu | Mở rộng | Dùng lại |
| :--- | :--- | :--- | :--- |
| Mô hình RC, trễ Elmore | Lab 0 | Lab 1, 2, 4, 6 | Lab 3, 5, 8, 9, 10 |
| MOSFET: vùng làm việc, $V_{th}$, body effect | Lab 1 | Lab 2, 4, 7, 8 | Lab 5, 10 |
| VTC, $V_M$, lề nhiễu | Lab 1 | Lab 2, 7, 8 ($SNM$) | Lab 5 |
| Định cỡ theo trường hợp xấu nhất | Lab 2 | Lab 3, 6, 9 | Lab 10 |
| Logical Effort | Lab 3 | Lab 6, 9 | Lab 10 |
| Đường đi Euler, chia sẻ khuếch tán, luật thiết kế | Lab 1 | Lab 2, 3, 6 | Lab 10 |
| Cổng truyền, tín hiệu không khôi phục | Lab 4 | Lab 5, 6 | Lab 8, 10 |
| Hai trạng thái bền và hồi tiếp tái tạo | Lab 5 | Lab 8 | Lab 10 |
| Setup, hold, clock-to-Q | Lab 5 | — | Lab 10 |
| Nút động, charge sharing | Lab 7 | Lab 8 | — |
| Kiến trúc số học (RCA, CLA) | Lab 6 | Lab 9 | Lab 10 |
| Ký sinh, PEX | Lab 1 | Lab 2–5 (Post-lab) | Lab 10 |
| DRC, LVS, PEX | Lab 1 | Lab 3 | Lab 10 |
| Toàn vẹn nguồn ($IR\text{-drop}$) | — | — | Lab 10 |

**Phụ thuộc bắt buộc theo kế hoạch (đề xuất):** Lab 0, 1, 2, 3, 5, 6, 10 là bài bắt buộc; Lab 4, 7, 8, 9 tùy chọn hoặc gộp. Vì vậy Lab 5 (cần `tg_gate`) và Lab 10 (cần `mux4_tg` và, nếu có, `cla_adder_4b`) cần cell dựng sẵn hoặc dùng mặc định `full_adder_1b` (RCA 4-bit); giảng viên cần chốt trước (xem Phần Z).

---

## A4. Bốn lớp kiến thức trong mỗi bài

| Lớp | Câu hỏi | Ví dụ (Lab 1) |
| :--- | :--- | :--- |
| 1. Hiện tượng vật lý | Điều gì xảy ra trong linh kiện/mạch? | Dòng qua kênh phụ thuộc $V_{GS}, V_{DS}$ |
| 2. Mô hình | Mô tả bằng công thức nào, đúng khi nào? | Công thức bậc hai, điều kiện bão hòa |
| 3. Phép đo | Đo đại lượng đó bằng lệnh/phương pháp nào? | `.dc` hai biến, trích $V_{th}$ |
| 4. Quyết định thiết kế | Kết quả dẫn đến lựa chọn nào? | Chọn $W_p/W_n$ để đặt $V_M$ |

Sinh viên yếu thường chỉ nhớ lớp 3 (thao tác). Mục tiêu của giảng viên là kéo sinh viên đi **cả bốn lớp**, và phiếu trình bày đầu buổi (T8) kiểm tra đúng việc này.

---

## A5. Phương pháp sư phạm: Dự đoán – Đo – Giải thích

1. **Dự đoán (Pre-lab):** sinh viên tính bằng tay một đại lượng, kèm lý do. Không cần chính xác, cần **có giả thuyết**.
2. **Đo (In-lab):** thực hiện phép đo theo quy trình. Ghi số và điều kiện đo.
3. **Giải thích (In-lab và Post-lab):** so sánh số đo với dự đoán, nêu **nguyên nhân vật lý** của chênh lệch (bão hòa vận tốc, body effect, ký sinh, bước thời gian…).

Nguyên tắc chấm: chấm **chất lượng giải thích sai lệch**, không chấm "khớp đáp án". Một sinh viên đo ra $1{,}5$ lần giá trị lý thuyết nhưng giải thích được vì sao đáng điểm hơn một sinh viên chép số đẹp.

---

## A6. Cấu trúc một chương trong bộ tài liệu này

| Mục | Nội dung | Cách dùng |
| :---: | :--- | :--- |
| 1. Mục đích sư phạm và vị trí | Sinh viên mang gì ra khỏi bài; kiến thức cần có trước | Mở đầu buổi giảng |
| 2. Giới thiệu chung | Khái niệm trung tâm, bối cảnh ngành | 3–5 phút đầu |
| 3. Ý nghĩa thực tiễn và ứng dụng | Vì sao quan trọng ngoài phòng thí nghiệm | Tạo động lực |
| 4. Khái niệm và thuật ngữ | Bảng định nghĩa, đơn vị | Thống nhất ngôn ngữ |
| 5. Mô hình và công thức | Phát biểu, điều kiện áp dụng, ví dụ số | Phần giảng chính |
| 6. Từ mô hình đến phép đo | Đại lượng $\to$ phép đo $\to$ kỳ vọng $\to$ bẫy | Chuẩn bị cho In-lab |
| 7. Giới hạn, sai số, hiểu lầm | Khi nào mô hình sai và vì sao | Phân tích sau đo |
| 8. Gợi ý giảng dạy | Kịch bản 10 phút, câu hỏi vấn đáp có ý trả lời, tiêu chí đạt | Dùng trực tiếp tại lớp |
| 9. Liên hệ và tài liệu đọc | Bài sau, sách tham khảo | Định hướng tự học |
| 10. Việc giảng viên phải xác nhận | Danh sách mục `[K]` | Làm **trước** buổi dạy |

---

## A7. Bảng Hằng số Chuẩn hóa & Quy ước Ký hiệu (Một nguồn sự thật)

### Bảng 1: Tham số PDK trích xuất trực tiếp từ `C5_models.txt`
| Tham số | Giá trị chuẩn | Nguồn xác thực | Ghi chú |
| :--- | :---: | :---: | :--- |
| Model & Level | `N` (NMOS), `P` (PMOS); `LEVEL = 3` | `[PDK]` | Bão hòa vận tốc dùng `VMAX=1.0E5`, `THETA=0.05/0.10`, `KAPPA=0.10/0.20` |
| $V_{DD}$; $\lambda_{DR}$; $L_{\min}$ | $5{,}0\,\text{V}$; $0{,}30\,\mu\text{m}$; $0{,}60\,\mu\text{m}$ | `[PDK]` | $L_{\min} = 2\lambda_{DR}$ |
| $V_{tn0}$; $\lvert V_{tp0} \rvert$ | $0{,}70\,\text{V}$; $0{,}80\,\text{V}$ | `[PDK]` | `VTO` trong `C5_models.txt` |
| $K'_n$; $K'_p$ | $120\,\mu\text{A/V}^2$; $40\,\mu\text{A/V}^2$ | `[PDK]` | `KP` trong `C5_models.txt`; $\mu_n/\mu_p \approx 3$ |
| $\gamma_n$; $\gamma_p$; $2\phi_F$ | $0{,}40\,\text{V}^{1/2}$; $0{,}50\,\text{V}^{1/2}$; $0{,}70\,\text{V}$ | `[PDK]` | `GAMMA`, `PHI` trong `C5_models.txt` |
| $T_{ox}$; $C_{ox}$ | $9{,}5\,\text{nm}$; $3{,}635\,\text{fF}/\mu\text{m}^2$ | `[PDK]` | `TOX=9.5E-9`; $C_{ox} = \varepsilon_{ox}/T_{ox}$ |
| $C_{GSO}, C_{GDO}$ | $0{,}20\,\text{fF}/\mu\text{m}$ ($2{,}0 \cdot 10^{-10}\,\text{F/m}$) | `[PDK]` | Tụ chồng lấp cổng–nguồn/máng |
| `INV_X1`; $C_{in}(\text{INV\_X1})$ | $W_n=4\lambda_{DR}, W_p=12\lambda_{DR}$; $11{,}43\,\text{fF}$ | `[suy dẫn]` | $C_{gate}(10{,}47\,\text{fF}) + C_{overlap}(0{,}96\,\text{fF})$ |
| $R_{on,n0}$; $R_{on,p0}$ | $969\,\Omega$; $992\,\Omega$ | `[suy dẫn]` | Triode sâu tại $V_{GS} = 5{,}0\,\text{V}$ |

### Bảng 2: Quy ước ký hiệu (một ký hiệu một nghĩa)
| Ký hiệu | Nghĩa | Ghi chú |
| :--- | :--- | :--- |
| $\lambda_{CLM}$ | Hệ số điều chế chiều dài kênh ($\text{V}^{-1}$) | Không dùng $\lambda$ trần |
| $\lambda_{DR}$ | Đơn vị lưới thiết kế ($0{,}30\,\mu\text{m}$) | Viết rõ $1\lambda_{DR} = 0{,}30\,\mu\text{m}$ |
| $\tau$ | Hằng số thời gian RC (Lab 0) | Khác $\tau_{LE}$ của Logical Effort |
| $\tau_{LE}$ | Đơn vị trễ Logical Effort (hệ số góc trễ inverter theo $h$) | Đo ở Lab 3 |
| $t_{pd}, t_{pHL}, t_{pLH}$ | Trễ truyền lan, mốc 50% – 50% | |
| $t_r, t_f$ | Thời gian lên/xuống, mốc 10% – 90% | |
| $g, h, p$ | Logical effort, electrical effort, parasitic delay | Lab 3 |
| $CR, PR$ | Cell ratio, pull-up ratio | Lab 8 |

---

## A8. Bố cục một buổi thực hành 135 phút (khung gợi ý)

| Phân đoạn | Thời gian | Việc của giảng viên |
| :--- | :---: | :--- |
| Cổng Pre-lab và trình bày | 10–15 phút | Kiểm chọn mẫu 2–3 sinh viên; hỏi vấn đáp 2 phút theo phiếu T8 |
| In-lab, phần mô phỏng | 60–70 phút | Đi quanh phòng; can thiệp theo bảng "bẫy thường gặp" |
| In-lab, phần thiết kế (Electric) | 30–40 phút | Cung cấp khung sẵn nếu cell dài |
| Tổng kết và ký nghiệm thu | 10 phút | Chốt số đo; thu tệp mô phỏng |

---

# PHẦN Z. TƯ VẤN BIÊN SOẠN VÀ KIỂM SOÁT CHẤT LƯỢNG

## Z1. Nguyên tắc nền tảng
1. **Một nguồn sự thật cho hằng số** (Bảng A7). Không tự suy đoán khác `C5_models.txt`.
2. **Phân tách Student Book và Teacher Book.** Student Book chỉ giữ khái niệm, công thức, phương pháp đo và tiêu chí; đáp án suy dẫn và benchmark số đặt ở Teacher Book.
3. **Phân biệt ba loại số liệu** (`[PDK]`, `[suy dẫn]`, `[K]`). Không dùng số `[suy dẫn]` làm ngưỡng đạt/trượt cứng khi chưa chạy SPICE.
4. **Mọi kết luận so sánh phải kèm điều kiện.**
5. **Không đặt số đáp án vào câu hỏi hoặc ví dụ lý thuyết trùng số Pre-lab.**

## Z2. Quy trình kiểm soát kỹ thuật (đề nghị áp dụng cho mọi bản phát hành)

| Bước | Việc làm | Công cụ trong repo | Lỗi bắt được |
| :---: | :--- | :--- | :--- |
| 1 | Quét tự động tệp văn bản | `scripts/audit_all_labs.py`, `scripts/audit_katex.py` | Ký tự điều khiển, `%` trong KaTeX, đường dẫn `file:///` |
| 2 | Kiểm tra tính nhất quán | Đối chiếu với Bảng A7 | $C_{in}$ mâu thuẫn, $\gamma$ khác nhau giữa Lab 4 và Lab 8 |
| 3 | **Kiểm chuỗi kích thích** | `scripts/verify_pulse_sequences.py` | `TD = 0` đảo thứ tự `000->111`, Evaluate trước Precharge, sườn D ngoài pha `clk=1` |
| 4 | Chạy mẫu toàn bộ netlist | LTspice + Electric trên máy phòng lab | Phép đo `FAILED`, sai cửa sổ đo |
| 5 | Chạy thử bởi sinh viên mẫu | Bấm giờ thực tế | Quỹ giờ 135', chỗ khó hiểu |
| 6 | Cập nhật Teacher Book từ số đo thật | Thay ô `[K]` bằng số đo thật | Ngưỡng đạt/trượt thực tế |

## Z3–Z6. Thiết kế bài tập, Viết tài liệu, Đánh giá & Danh sách kiểm
- **Mỗi phép đo** phải ghi rõ mốc (50% hay 10%–90%), sườn (lên/xuống), điều kiện đầu (`.ic`) và cửa sổ (`FROM/TO`).
- **Tối ưu hóa** (Keeper, $CR$) phải đo ít nhất 2 đại lượng đánh đổi.
- **Layout/PEX** chỉ tập trung ở bài trọng điểm (Lab 1, Lab 3, Lab 10 lát cắt 1-bit `alu_1b_slice`).
- **Trước buổi dạy:** đã chạy bản gold trên máy phòng lab; đã kiểm `verify_pulse_sequences.py`; đã chuẩn bị phiếu T8 và bảng thao tác chuẩn Electric/LTspice.
