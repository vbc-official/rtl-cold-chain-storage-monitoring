#!/usr/bin/env python3
"""Python runner and input validator for rtl-cold-chain-storage-monitoring."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
