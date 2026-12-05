$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
python -m pip install pyinstaller==6.12.0
if ($LASTEXITCODE -ne 0) { throw 'PyInstaller installation failed' }
python -m PyInstaller --noconfirm --clean --windowed --onefile --name FruitHackathon --paths src --add-data 'licenses;licenses' --add-data 'assets;assets' run_app.py
if ($LASTEXITCODE -ne 0) { throw 'Build failed' }
Write-Host 'Ready: dist/FruitHackathon.exe'
