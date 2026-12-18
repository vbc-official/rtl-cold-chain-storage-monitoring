<#
.SYNOPSIS
PowerShell runner for standalone skill repository rtl-cold-chain-storage-monitoring.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/rtl-cold-chain-storage-monitoring'
)

$ErrorActionPreference = 'Stop'
$SkillId = '221'
$SkillSlug = 'rtl-cold-chain-storage-monitoring'
$RepoUrl = 'https://github.com/vbc-official/rtl-cold-chain-storage-monitoring.git'

$RequiredInputs = @(
    @{ Field = 'Ngưỡng nhiệt độ tiêu chuẩn'; Detail = 'Dải nhiệt độ cho phép của từng nhóm hàng: Hàng mát (2°C đến 8°C), Hàng đông lạnh (-18°C đến -22°C), Nhiệt độ phòng kiểm soát (15°C đến 25°C).' },
    @{ Field = 'Thiết bị bảo quản & Đo lường'; Detail = 'Kho lạnh, tủ đông, tủ mát trưng bày, thùng giữ nhiệt, đá gel và nhiệt kế tự ghi (Data Logger) hoặc cảm biến IoT.' },
    @{ Field = 'Quy trình giao nhận'; Detail = 'Lịch nhập hàng từ NCC, thời gian xếp dỡ hàng tại cửa kho và phương tiện vận chuyển lạnh/chặng cuối.' },
    @{ Field = 'Nguồn điện dự phòng'; Detail = 'Máy phát điện hoặc bộ lưu điện UPS và quy trình xử lý khi sự cố mất điện/hỏng máy nén.' }
)
$Checklist = @(
    'Quy trình SOP kiểm soát chuỗi cung ứng lạnh từ Nhập kho - Lưu trữ - Đóng gói - Giao hàng.',
    'Biểu mẫu Nhật ký theo dõi nhiệt độ hàng ngày và Biên bản kiểm tra nhiệt độ xe/hàng nhập.',
    'Bảng định mức đóng gói giữ nhiệt (loại thùng, số lượng đá gel theo thời gian giao hàng).',
    'Kịch bản ứng phó khẩn cấp khi mất điện, hỏng máy lạnh hoặc phát hiện vượt ngưỡng nhiệt độ.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Giám sát nhiệt độ và bảo quản hàng hóa chuỗi cung ứng lạnh'
            Category = 'Bán lẻ, POS, Kho vận & Chuỗi cung ứng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
