import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "221",
  "slug": "rtl-cold-chain-storage-monitoring",
  "title": "Giám sát nhiệt độ và bảo quản hàng hóa chuỗi cung ứng lạnh",
  "description": "Thiết lập quy trình kiểm soát nhiệt độ liên tục (Cold Chain) từ khâu nhận hàng, lưu trữ kho lạnh/tủ mát đến vận chuyển giao hàng chặng cuối cho thực phẩm tươi sống, đông lạnh, sữa, vắc-xin hoặc dược mỹ phẩm nhạy cảm nhiệt độ.",
  "category": "Bán lẻ, POS, Kho vận & Chuỗi cung ứng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Ngưỡng nhiệt độ tiêu chuẩn",
      "detail": "Dải nhiệt độ cho phép của từng nhóm hàng: Hàng mát (2°C đến 8°C), Hàng đông lạnh (-18°C đến -22°C), Nhiệt độ phòng kiểm soát (15°C đến 25°C)."
    },
    {
      "field": "Thiết bị bảo quản & Đo lường",
      "detail": "Kho lạnh, tủ đông, tủ mát trưng bày, thùng giữ nhiệt, đá gel và nhiệt kế tự ghi (Data Logger) hoặc cảm biến IoT."
    },
    {
      "field": "Quy trình giao nhận",
      "detail": "Lịch nhập hàng từ NCC, thời gian xếp dỡ hàng tại cửa kho và phương tiện vận chuyển lạnh/chặng cuối."
    },
    {
      "field": "Nguồn điện dự phòng",
      "detail": "Máy phát điện hoặc bộ lưu điện UPS và quy trình xử lý khi sự cố mất điện/hỏng máy nén."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra nhiệt độ tâm sản phẩm ngay tại cổng nhập hàng",
      "actions": [
        "Đo nhiệt độ thùng xe lạnh và đo nhiệt độ bề mặt/tâm sản phẩm bằng súng bắn nhiệt độ hồng ngoại hoặc nhiệt kế đầu dò trước khi cho nhập kho.",
        "Từ chối nhận hàng ngay nếu nhiệt độ vượt ngưỡng cho phép (ví dụ hàng đông lạnh > -15°C hoặc có dấu hiệu rã đông rồi cấp đông lại) và lập biên bản trả hàng."
      ]
    },
    {
      "stepTitle": "Sắp xếp lưu trữ đảm bảo luồng khí lạnh lưu thông",
      "actions": [
        "Đưa hàng vào kho lạnh/tủ mát trong vòng tối đa 15-20 phút sau khi dỡ xuống xe (giảm thiểu thời gian chờ ở nhiệt độ phòng).",
        "Xếp hàng cách tường, cách trần và cách dàn lạnh ít nhất 15-30cm, không xếp quá vạch tải (Load Line) của tủ mát/tủ đông để khí lạnh lưu thông đều."
      ]
    },
    {
      "stepTitle": "Giám sát nhiệt độ liên tục và ghi nhận nhật ký (24/7)",
      "actions": [
        "Lắp đặt cảm biến IoT cảnh báo tức thời qua SMS/App khi nhiệt độ vượt ngưỡng trong 15 phút; kết hợp ghi nhật ký nhiệt độ thủ công tối thiểu 2-3 lần/ngày tại điểm nóng nhất của kho/tủ.",
        "Hiệu chuẩn (Calibrate) định kỳ thiết bị đo nhiệt độ 6-12 tháng/lần để đảm bảo độ chính xác."
      ]
    },
    {
      "stepTitle": "Kiểm soát chuỗi lạnh khi đóng gói và giao hàng chặng cuối",
      "actions": [
        "Sử dụng thùng xốp/túi giữ nhiệt chuyên dụng kèm đá gel (Gel Pack) đã cấp đông đủ giờ theo định mức mùa nóng/lạnh và khoảng cách giao hàng.",
        "Ưu tiên giao hỏa tốc (trong 1-2 giờ) đối với đơn hàng tươi sống/đông lạnh nội thành; dùng xe tải lạnh cho tuyến liên tỉnh."
      ]
    },
    {
      "stepTitle": "Kích hoạt quy trình ứng phó sự cố đứt gãy chuỗi lạnh (Excursion)",
      "actions": [
        "Khi mất điện hoặc hỏng tủ: đóng kín cửa tủ/kho (giữ nhiệt được 4-6 giờ), bật máy phát điện hoặc di chuyển hàng sang tủ dự phòng.",
        "Cách ly lô hàng bị vượt ngưỡng nhiệt độ (Quarantine), đánh giá cảm quan/kiểm nghiệm chất lượng trước khi quyết định tiêu hủy hay sử dụng, ghi nhận vào hồ sơ sự cố."
      ]
    }
  ],
  "rules": [
    "Quy tắc 20 phút Vàng: Tổng thời gian hàng lạnh/đông lạnh nằm ở nhiệt độ môi trường trong quá trình bốc xếp từ xe vào kho không được vượt quá 20 phút.",
    "Ngưỡng nhiệt độ bảo quản chuẩn: Đông lạnh <= -18°C (dung sai tối đa khi rã đông tự động của tủ không quá -15°C); Bảo quản mát: +2°C đến +8°C.",
    "Nguyên tắc Không cấp đông lại (No Refreezing): Thực phẩm đông lạnh đã bị rã đông hoàn toàn tuyệt đối không được cấp đông lại để bán."
  ],
  "pitfalls": [
    "Xếp hàng hóa bịt kín khe thổi gió lạnh hoặc chất cao hơn vạch đỏ (Load Line) trong tủ mát siêu thị khiến lớp hàng phía trên bị hỏng dù máy vẫn chạy.",
    "Chỉ đặt cảm biến nhiệt độ ngay sát dàn lạnh (nơi lạnh nhất) làm báo cáo luôn đẹp nhưng khu vực gần cửa tủ lại bị quá nhiệt.",
    "Mở cửa kho lạnh liên tục khi kiểm kê hoặc soạn hàng mà không có rèm nhựa PVC chắn nhiệt gây đóng tuyết dàn lạnh và tăng tiền điện."
  ],
  "checklist": [
    "Quy trình SOP kiểm soát chuỗi cung ứng lạnh từ Nhập kho - Lưu trữ - Đóng gói - Giao hàng.",
    "Biểu mẫu Nhật ký theo dõi nhiệt độ hàng ngày và Biên bản kiểm tra nhiệt độ xe/hàng nhập.",
    "Bảng định mức đóng gói giữ nhiệt (loại thùng, số lượng đá gel theo thời gian giao hàng).",
    "Kịch bản ứng phó khẩn cấp khi mất điện, hỏng máy lạnh hoặc phát hiện vượt ngưỡng nhiệt độ."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
