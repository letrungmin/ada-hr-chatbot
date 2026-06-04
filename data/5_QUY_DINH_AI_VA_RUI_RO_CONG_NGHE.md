# KHUNG QUẢN TRỊ RỦI RO CÔNG NGHỆ VÀ TRÍ TUỆ NHÂN TẠO

## Chương 1: Trí tuệ Nhân tạo và Mã nguồn mở (OSS)

### Điều 1. Quy định sử dụng Trí tuệ Nhân tạo (GenAI)
**1.1. Lệnh cấm AI Công cộng:** Tuyệt đối nghiêm cấm đưa Dữ liệu Mật (Đặc biệt là Source Code, Thông tin thẻ tín dụng Khách hàng, BCTC) vào các công cụ AI Public như ChatGPT, Claude, Gemini.
**1.2. Môi trường hợp lệ:** Nhân viên chỉ được phép sử dụng hệ thống AI do phòng IT của Ada cấp phép, triển khai trên môi trường Local hoặc Private Cloud nội bộ.

### Điều 2. Giám sát GenAI (Prompt Logging)
**2.1.** Mọi lệnh truy vấn (Prompt) của nhân viên nhập vào hệ thống AI nội bộ sẽ được lưu vết (Logging) trong vòng 90 ngày để phục vụ thanh tra bảo mật định kỳ.

### Điều 3. Giấy phép Mã nguồn mở (Open Source License)
**3.1. Whitelist (Được phép dùng):** Các thư viện mã nguồn mở có giấy phép MIT, Apache 2.0, và BSD 3-Clause được tự do sử dụng.
**3.2. Blacklist (Cấm tuyệt đối):** Nghiêm cấm đưa bất kỳ thư viện nào mang giấy phép GPL v2, GPL v3 (Viral License) vào Core Trading System.
**3.3. Chế tài vi phạm:** Lập trình viên vi phạm Điều 3.2 sẽ bị sa thải ngay lập tức do nguy cơ làm lộ mã nguồn đóng của Tập đoàn.

## Chương 2: Tích hợp API và Quản lý Truy cập

### Điều 4. Tích hợp API của Bên thứ ba (3rd Party API)
**4.1.** Mọi API gọi ra các dịch vụ bên ngoài (SMS Gateway, OCR) phải được bọc qua một lớp API Gateway nội bộ.
**4.2. Data Masking:** Dữ liệu định danh cá nhân (PII) như số CMND, số thẻ tín dụng phải được làm mờ (Masking) trước khi truyền qua API ra bên ngoài.

### Điều 5. Vòng đời Tài khoản (User Lifecycle)
**5.1.** Khi có nhân sự nghỉ việc, tài khoản hệ thống (Active Directory, Email, VPN) của nhân sự đó phải bị Khóa (Disable) ngay lập tức trong vòng tối đa 24 giờ kể từ ngày làm việc cuối cùng.

### Điều 6. Quy tắc Mật khẩu
**6.1.** Mật khẩu hệ thống phải dài tối thiểu 12 ký tự (Bao gồm chữ hoa, chữ thường, số, ký tự đặc biệt).
**6.2.** Bắt buộc đổi mật khẩu 90 ngày/lần. Hệ thống sẽ chặn nếu đặt trùng với 03 mật khẩu gần nhất.

## Chương 3: Triển khai Phần mềm và SLA Sự cố

### Điều 7. Quy trình Triển khai (SDLC)
**7.1. Phân tách môi trường:** Mọi ứng dụng phải đi qua 04 môi trường: DEV -> UAT -> PRE-PROD -> PROD.
**7.2. Code Review:** Mọi dòng code phải được đẩy lên Git nội bộ và có ít nhất 01 Senior Developer thực hiện Code Review và Approve trước khi Merge vào nhánh Master.

### Điều 8. Cam kết Mức độ Dịch vụ (Incident SLA)
**8.1. SEV-1 (Sập hệ thống giao dịch/Lộ dữ liệu):** IT phải phản hồi trong 15 phút, giải quyết trong 2 giờ.
**8.2. SEV-2 (Lỗi chức năng quan trọng nhưng có Workaround):** Phản hồi 30 phút, giải quyết 8 giờ.
**8.3. SEV-3 (Lỗi giao diện, text):** Phản hồi 4 giờ, giải quyết trong Sprint tiếp theo.

### Điều 9. Báo cáo Post-Mortem và Backup
**9.1.** Sau khi khắc phục lỗi SEV-1, đội dự án phải viết báo cáo Root-cause Analysis (Post-Mortem) trong vòng 48 giờ.
**9.2. Backup Dữ liệu:** Tuân thủ quy tắc 3-2-1 (3 bản sao, 2 định dạng, 1 bản lưu off-site). Thời gian phục hồi (RTO) tối đa 4 giờ.