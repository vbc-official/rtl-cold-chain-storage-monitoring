# Giám sát nhiệt độ và bảo quản hàng hóa chuỗi cung ứng lạnh

> **Nhóm chuyên môn:** Bán lẻ, POS, Kho vận & Chuỗi cung ứng | **Kho độc lập:** `vbc-official/rtl-cold-chain-storage-monitoring` | **Giấy phép:** MIT

Thiết lập quy trình kiểm soát nhiệt độ liên tục (Cold Chain) từ khâu nhận hàng, lưu trữ kho lạnh/tủ mát đến vận chuyển giao hàng chặng cuối cho thực phẩm tươi sống, đông lạnh, sữa, vắc-xin hoặc dược mỹ phẩm nhạy cảm nhiệt độ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Giám sát nhiệt độ và bảo quản hàng hóa chuỗi cung ứng lạnh** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Kinh doanh thực phẩm tươi sống, hàng đông lạnh, đồ uống bảo quản mát, bánh kem hoặc dược phẩm/mỹ phẩm yêu cầu bảo quản lạnh.
- Gặp tình trạng hàng bị hư hỏng, chảy nước, biến chất trước hạn sử dụng do đứt gãy chuỗi lạnh (Temperature Excursion) khi mất điện hoặc giao hàng.
- Cần hồ sơ nhật ký nhiệt độ đạt chuẩn phục vụ kiểm tra An toàn thực phẩm (VSATTP) hoặc tiêu chuẩn GDP/GSP.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `rtl-cold-chain-storage-monitoring` để thực hiện: Giám sát nhiệt độ và bảo quản hàng hóa chuỗi cung ứng lạnh."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Giám sát nhiệt độ và bảo quản hàng hóa chuỗi cung ứng lạnh."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Giám sát nhiệt độ và bảo quản hàng hóa chuỗi cung ứng lạnh."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật An toàn thực phẩm 55/2010/QH12 và các Quy chuẩn kỹ thuật quốc gia (QCVN) về điều kiện bảo quản thực phẩm tươi sống, đông lạnh.
- Tiêu chuẩn HACCP / ISO 22000 về kiểm soát điểm tới hạn (CCP) nhiệt độ bảo quản thực phẩm.
- Thông tư 03/2018/TT-BYT (GDP) và Thông tư 36/2018/TT-BYT (GSP) đối với dược phẩm, vắc-xin bảo quản lạnh (nếu áp dụng cho ngành dược).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Ngưỡng nhiệt độ tiêu chuẩn** | Dải nhiệt độ cho phép của từng nhóm hàng: Hàng mát (2°C đến 8°C), Hàng đông lạnh (-18°C đến -22°C), Nhiệt độ phòng kiểm soát (15°C đến 25°C). |
| **Thiết bị bảo quản & Đo lường** | Kho lạnh, tủ đông, tủ mát trưng bày, thùng giữ nhiệt, đá gel và nhiệt kế tự ghi (Data Logger) hoặc cảm biến IoT. |
| **Quy trình giao nhận** | Lịch nhập hàng từ NCC, thời gian xếp dỡ hàng tại cửa kho và phương tiện vận chuyển lạnh/chặng cuối. |
| **Nguồn điện dự phòng** | Máy phát điện hoặc bộ lưu điện UPS và quy trình xử lý khi sự cố mất điện/hỏng máy nén. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Ngưỡng nhiệt độ tiêu chuẩn": "<Dải nhiệt độ cho phép của từng nhóm hàng: Hàng m>",
  "Thiết bị bảo quản & Đo lường": "<Kho lạnh, tủ đông, tủ mát trưng bày, thùng giữ n>",
  "Quy trình giao nhận": "<Lịch nhập hàng từ NCC, thời gian xếp dỡ hàng tại>",
  "Nguồn điện dự phòng": "<Máy phát điện hoặc bộ lưu điện UPS và quy trình >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra nhiệt độ tâm sản phẩm ngay tại cổng nhập hàng
  - Đo nhiệt độ thùng xe lạnh và đo nhiệt độ bề mặt/tâm sản phẩm bằng súng bắn nhiệt độ hồng ngoại hoặc nhiệt kế đầu dò trước khi cho nhập kho.
  - Từ chối nhận hàng ngay nếu nhiệt độ vượt ngưỡng cho phép (ví dụ hàng đông lạnh > -15°C hoặc có dấu hiệu rã đông rồi cấp đông lại) và lập biên bản trả hàng.

### Bước 2: Sắp xếp lưu trữ đảm bảo luồng khí lạnh lưu thông
  - Đưa hàng vào kho lạnh/tủ mát trong vòng tối đa 15-20 phút sau khi dỡ xuống xe (giảm thiểu thời gian chờ ở nhiệt độ phòng).
  - Xếp hàng cách tường, cách trần và cách dàn lạnh ít nhất 15-30cm, không xếp quá vạch tải (Load Line) của tủ mát/tủ đông để khí lạnh lưu thông đều.

### Bước 3: Giám sát nhiệt độ liên tục và ghi nhận nhật ký (24/7)
  - Lắp đặt cảm biến IoT cảnh báo tức thời qua SMS/App khi nhiệt độ vượt ngưỡng trong 15 phút; kết hợp ghi nhật ký nhiệt độ thủ công tối thiểu 2-3 lần/ngày tại điểm nóng nhất của kho/tủ.
  - Hiệu chuẩn (Calibrate) định kỳ thiết bị đo nhiệt độ 6-12 tháng/lần để đảm bảo độ chính xác.

### Bước 4: Kiểm soát chuỗi lạnh khi đóng gói và giao hàng chặng cuối
  - Sử dụng thùng xốp/túi giữ nhiệt chuyên dụng kèm đá gel (Gel Pack) đã cấp đông đủ giờ theo định mức mùa nóng/lạnh và khoảng cách giao hàng.
  - Ưu tiên giao hỏa tốc (trong 1-2 giờ) đối với đơn hàng tươi sống/đông lạnh nội thành; dùng xe tải lạnh cho tuyến liên tỉnh.

### Bước 5: Kích hoạt quy trình ứng phó sự cố đứt gãy chuỗi lạnh (Excursion)
  - Khi mất điện hoặc hỏng tủ: đóng kín cửa tủ/kho (giữ nhiệt được 4-6 giờ), bật máy phát điện hoặc di chuyển hàng sang tủ dự phòng.
  - Cách ly lô hàng bị vượt ngưỡng nhiệt độ (Quarantine), đánh giá cảm quan/kiểm nghiệm chất lượng trước khi quyết định tiêu hủy hay sử dụng, ghi nhận vào hồ sơ sự cố.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc 20 phút Vàng: Tổng thời gian hàng lạnh/đông lạnh nằm ở nhiệt độ môi trường trong quá trình bốc xếp từ xe vào kho không được vượt quá 20 phút.
- Ngưỡng nhiệt độ bảo quản chuẩn: Đông lạnh <= -18°C (dung sai tối đa khi rã đông tự động của tủ không quá -15°C); Bảo quản mát: +2°C đến +8°C.
- Nguyên tắc Không cấp đông lại (No Refreezing): Thực phẩm đông lạnh đã bị rã đông hoàn toàn tuyệt đối không được cấp đông lại để bán.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Xếp hàng hóa bịt kín khe thổi gió lạnh hoặc chất cao hơn vạch đỏ (Load Line) trong tủ mát siêu thị khiến lớp hàng phía trên bị hỏng dù máy vẫn chạy.
- [!] Chỉ đặt cảm biến nhiệt độ ngay sát dàn lạnh (nơi lạnh nhất) làm báo cáo luôn đẹp nhưng khu vực gần cửa tủ lại bị quá nhiệt.
- [!] Mở cửa kho lạnh liên tục khi kiểm kê hoặc soạn hàng mà không có rèm nhựa PVC chắn nhiệt gây đóng tuyết dàn lạnh và tăng tiền điện.

### Checklist đầu ra bắt buộc
- [ ] Quy trình SOP kiểm soát chuỗi cung ứng lạnh từ Nhập kho - Lưu trữ - Đóng gói - Giao hàng.
- [ ] Biểu mẫu Nhật ký theo dõi nhiệt độ hàng ngày và Biên bản kiểm tra nhiệt độ xe/hàng nhập.
- [ ] Bảng định mức đóng gói giữ nhiệt (loại thùng, số lượng đá gel theo thời gian giao hàng).
- [ ] Kịch bản ứng phó khẩn cấp khi mất điện, hỏng máy lạnh hoặc phát hiện vượt ngưỡng nhiệt độ.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/rtl-cold-chain-storage-monitoring.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\rtl-cold-chain-storage-monitoring` (Windows) hoặc `~/.gemini/config/plugins/rtl-cold-chain-storage-monitoring` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/rtl-cold-chain-storage-monitoring/` vào `.agents/skills/rtl-cold-chain-storage-monitoring` hoặc `.claude/skills/rtl-cold-chain-storage-monitoring`.

### Cấu trúc tệp trong Repository
```text
rtl-cold-chain-storage-monitoring/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/rtl-cold-chain-storage-monitoring/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
