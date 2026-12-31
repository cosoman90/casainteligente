# Deploy completo del proyecto (tras credenciales del usuario).
# Requisitos previos:
#   1. git configurado (git config user.name/email)
#   2. Repo remoto creado en GitHub (llega a https://github.com/new)
#   3. Copia este archivo, ajusta REMOTE_URL y ejecútalo.
$ErrorActionPreference = "Stop"

param(
    [Parameter(Mandatory = $true)]
    [string]$RemoteUrl   # ej. https://github.com/tuusuario/casainteligente.git
)

Write-Host "==> Build estático" -ForegroundColor Cyan
python website/build.py
if ($LASTEXITCODE -ne 0) { throw "Build falló" }

Write-Host "==> Verificación de enlaces" -ForegroundColor Cyan
python website/_verify.py
if ($LASTEXITCODE -ne 0) { throw "Verificación reportó páginas rotas" }

Write-Host "==> Commit" -ForegroundColor Cyan
git add -A
git commit -m "chore: initial site build (43 pages, Netlify-ready)"
if ($LASTEXITCODE -ne 0) { Write-Host "Nada que commitear (o commit falló)" -ForegroundColor Yellow }

Write-Host "==> Push a $RemoteUrl" -ForegroundColor Cyan
git remote remove origin 2>$null
git remote add origin $RemoteUrl
git branch -M main
git push -u origin main

Write-Host ""
Write-Host "LISTO. Ahora en Netlify:" -ForegroundColor Green
Write-Host "  1. https://app.netlify.com -> Add new site -> Import from GitHub"
Write-Host "  2. Selecciona el repo. Netlify lee netlify.toml (comando + publish dir) automáticamente."
Write-Host "  3. Deploy. URL pública quedará en https://<nombre>.netlify.app"
