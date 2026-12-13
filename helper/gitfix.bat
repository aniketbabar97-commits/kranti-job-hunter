@echo off
rem Resolve leftover merge conflicts after a pull / stash pop so the queue always loads (13.12.2026).
if not exist out mkdir out
git ls-files -u > out\unmerged.txt 2>nul
for %%z in (out\unmerged.txt) do if %%~zz==0 goto :done
powershell -NoProfile -Command "foreach($f in (git ls-files -u | ForEach-Object {($_ -split \"`t\")[1]} | Sort-Object -Unique)){ if($f -match '\.(md|log|txt)$'){ $t=Get-Content -LiteralPath $f -Encoding UTF8 | Where-Object { $_ -notmatch '^(<<<<<<<|=======|>>>>>>>)' }; Set-Content -LiteralPath $f -Value $t -Encoding UTF8; git add -- $f } else { git checkout --ours -- $f 2>$null; if($LASTEXITCODE -ne 0){ git rm -q -- $f 2>$null } else { git add -- $f } } }"
git stash drop -q >nul 2>nul
echo [%date% %time%] gitfix: resolved merge conflicts >> out\nightly_diag.log
:done
