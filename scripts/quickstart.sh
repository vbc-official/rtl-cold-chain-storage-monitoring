#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="221"
SKILL_SLUG="rtl-cold-chain-storage-monitoring"
REPO_URL="https://github.com/vbc-official/rtl-cold-chain-storage-monitoring.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Ngưỡng nhiệt độ tiêu chuẩn" "Dải nhiệt độ cho phép của từng nhóm hàng: Hàng mát (2°C đến 8°C), Hàng đông lạnh (-18°C đến -22°C), Nhiệt độ phòng kiểm soát (15°C đến 25°C)."
  printf '  - %s: %s\n' "Thiết bị bảo quản & Đo lường" "Kho lạnh, tủ đông, tủ mát trưng bày, thùng giữ nhiệt, đá gel và nhiệt kế tự ghi (Data Logger) hoặc cảm biến IoT."
  printf '  - %s: %s\n' "Quy trình giao nhận" "Lịch nhập hàng từ NCC, thời gian xếp dỡ hàng tại cửa kho và phương tiện vận chuyển lạnh/chặng cuối."
  printf '  - %s: %s\n' "Nguồn điện dự phòng" "Máy phát điện hoặc bộ lưu điện UPS và quy trình xử lý khi sự cố mất điện/hỏng máy nén."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Quy trình SOP kiểm soát chuỗi cung ứng lạnh từ Nhập kho - Lưu trữ - Đóng gói - Giao hàng."
  printf '%s\n' "2. [ ] Biểu mẫu Nhật ký theo dõi nhiệt độ hàng ngày và Biên bản kiểm tra nhiệt độ xe/hàng nhập."
  printf '%s\n' "3. [ ] Bảng định mức đóng gói giữ nhiệt (loại thùng, số lượng đá gel theo thời gian giao hàng)."
  printf '%s\n' "4. [ ] Kịch bản ứng phó khẩn cấp khi mất điện, hỏng máy lạnh hoặc phát hiện vượt ngưỡng nhiệt độ."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
