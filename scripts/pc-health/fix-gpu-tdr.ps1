# fix-gpu-tdr.ps1 - reversible GPU stability tweaks for the GTX 1060 / X58 PC.
# Run as Administrator (one UAC prompt). Needs a reboot to take effect.
# Undo: run with -Undo (restores the values saved in gpu-reg-backup.json).
param([switch]$Undo)
$key  = 'HKLM:\SYSTEM\CurrentControlSet\Control\GraphicsDrivers'
$bak  = Join-Path $PSScriptRoot 'gpu-reg-backup.json'
$names = 'HwSchMode','TdrDelay','TdrDdiDelay'
if ($Undo) {
  $saved = Get-Content $bak | ConvertFrom-Json
  foreach ($n in $names) {
    if ($null -eq $saved.$n) { Remove-ItemProperty $key -Name $n -EA SilentlyContinue }
    else { Set-ItemProperty $key -Name $n -Value ([int]$saved.$n) -Type DWord }
  }
  'Restored. Reboot to apply.'; return
}
$cur = Get-ItemProperty $key
$o = @{}; foreach ($n in $names) { $o[$n] = $cur.$n }
$o | ConvertTo-Json | Set-Content $bak -Encoding utf8
# 1. Turn off Hardware-accelerated GPU scheduling (HAGS): flaky on Pascal + very old chipsets.
Set-ItemProperty $key -Name HwSchMode   -Value 1  -Type DWord
# 2. Give the GPU 10s (default 2s) before Windows declares a timeout (TDR).
Set-ItemProperty $key -Name TdrDelay    -Value 10 -Type DWord
Set-ItemProperty $key -Name TdrDdiDelay -Value 10 -Type DWord
# 3. Never let PCIe link power saving or sleep kick in on this desktop.
powercfg /setacvalueindex SCHEME_CURRENT SUB_PCIEXPRESS ASPM 0
powercfg /change standby-timeout-ac 0
powercfg /setactive SCHEME_CURRENT
'Done. Backup saved to ' + $bak + '. Reboot to apply.'
