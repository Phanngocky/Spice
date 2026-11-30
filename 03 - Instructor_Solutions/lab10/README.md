# Lab 10 — Đáp án & Tài liệu Giảng viên (Capstone ALU 4-bit)

Thư mục này chứa tài liệu đáp án chuẩn và hướng dẫn nghiệm thu cho **Lab 10: Tích hợp Vi mạch ALU 4-bit** (`2 buổi × 135 phút`).

## Danh sách tệp
- [dap_an_chi_tiet_lab10.md](./dap_an_chi_tiet_lab10.md): Đáp án đầy đủ Pre-lab (kiểm đếm `404 T` Baseline RCA / `456 T` Optional CLA / `88 T` lát cắt 1-bit), bảng 6 vector kiểm thử, phân tích ngân sách thời gian ($T_{\min} = 650\,\text{ps}$ / $f_{\max} = 1{,}54\,\text{GHz}$ pre-layout cho RCA), công thức đo $IR\text{-drop}$ và tiêu chí nghiệm thu layout `alu_1b_slice` (DRC/LVS/PEX).

## Lưu ý triển khai
- Sử dụng tệp mô hình chuẩn: `04 - Models_and_Libraries/C5_models.txt` (NMOS = `N`, PMOS = `P`).
- Xác minh toàn bộ số học và ngân sách thời gian bằng:
  ```powershell
  python scripts/verify_lab10_new.py
  ```
- Không chia sẻ trực tiếp thư mục `03 - Instructor_Solutions/` cho sinh viên; chỉ phát các tệp trong `02 - Student Workbook/`.
