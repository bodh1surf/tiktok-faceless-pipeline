# PC health log (owner's render PC)

## Machine
- GPU: GTX 1060 6GB, driver 582.78 (installed 16 Nov 2026; Pascal is on NVIDIA's legacy/security branch)
- CPU/board: Intel i7 950 on Gigabyte X58A-UD3R, BIOS FH (2012). About 14 years old.
- RAM: 14 GB from 5 mixed sticks (2+4+2+4+2 GB) on a triple-channel board.
- Windows 10 22H2, VBS/Hyper-V on (WSL + Docker), HAGS on, power plan High performance.

## Diagnosis (6 Dec 2026)
- Crashes are chronic, not new: 161 unexpected restarts since 8 Aug 2026 (about 1-2 a day).
  They span more than one NVIDIA driver, so the driver alone is not the cause.
- About 60% of restarts have **no bugcheck and no dump** (Kernel-Power 41, code 0): the PC just
  lost power or hard-froze. That is the signature of a power problem (PSU or GPU power cable)
  or a hard hang, not a software crash.
- The rest are **0x116 VIDEO_TDR_FAILURE** with arg3 0xC000009A (driver could not recover the GPU),
  plus one **0x133 DPC_WATCHDOG** (5 Dec). nvlddmkm event 153 (GPU error) logged before several.
- No WHEA hardware errors logged. GPU temps fine (53 C idle, 59 C under load). No overclock tools running.
- Windows Updates last installed Sep 2026; system file store check was clean (27 Nov).

**Most likely cause:** power delivery. An old PSU (or a worn PCIe 6-pin cable/adaptor) sagging
when the GPU changes clock state makes the card drop off the bus (TDR) or kills the PC outright.
Contributing: HAGS on a 2009 chipset, and the mismatched RAM (possible cause of the 0x133).

## Fix plan
1. [x] Software tweaks (reversible): `scripts/pc-health/fix-gpu-tdr.ps1` as admin, then reboot.
   Turns HAGS off, TDR timeout 2s -> 10s, PCIe power saving off, no sleep. Undo with `-Undo`.
2. [x] Clean reinstall of NVIDIA 582.78 (or newer if nvidia.com lists one for the 1060), "Clean install" ticked.
3. [ ] Hardware check by owner (PC off, unplugged): reseat GPU, make sure the GPU power plug is a
   real PCIe 6/8-pin straight from the PSU (no Molex adaptor), note PSU make/wattage.
   If crashes continue after 1-2, replace the PSU (a good 450-550W 80+ unit).
4. [ ] Windows Memory Diagnostic (needs a reboot) to rule out the mixed RAM.
5. [ ] No heavy GPU renders until the PC has run 48h without an unexpected restart.

## Log
- 2026-12-06: diagnosis above; fix script written and applied (HwSchMode=1, TdrDelay/TdrDdiDelay=10, ASPM off). Backup in scripts/pc-health/gpu-reg-backup.json.
- 2026-12-06: NVIDIA 582.78 (latest for the 1060 per nvidia.com, signature checked) clean install. First run (-clean) removed the old
  driver then failed (installer exit 0x80070005); Windows Update dropped in 560.94 as a fallback. Second run (-s -noreboot) installed
  582.78 fine (the installer still reports 0x80070005, so ignore that code). GPU and HD audio show OK. Waiting on one reboot.
- If Windows Update swaps the driver back to an old one, block driver updates for the GPU.
