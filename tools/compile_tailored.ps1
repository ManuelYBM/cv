$ErrorActionPreference = 'Stop'

$projectRoot = Split-Path -Parent $PSScriptRoot
$applications = Join-Path $projectRoot 'applications'
$build = Join-Path $applications 'build'
$generator = Join-Path $PSScriptRoot 'build_tailored_cvs.py'

python $generator
if ($LASTEXITCODE -ne 0) {
    throw 'No se pudieron generar los archivos LaTeX adaptados.'
}

$latex = Get-Command pdflatex -ErrorAction SilentlyContinue
if ($latex) {
    $latexPath = $latex.Source
} else {
    $latexPath = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
}

if (-not (Test-Path -LiteralPath $latexPath)) {
    throw 'No se encontró pdflatex. Instala MiKTeX o agrega pdflatex al PATH.'
}

New-Item -ItemType Directory -Force -Path $build | Out-Null

Get-ChildItem -LiteralPath $applications -Filter '*.tex' | ForEach-Object {
    & $latexPath `
        -interaction=nonstopmode `
        -halt-on-error `
        "-output-directory=$build" `
        $_.FullName | Out-Null

    if ($LASTEXITCODE -ne 0) {
        throw "Falló la compilación de $($_.Name). Revisa el log en applications\build."
    }

    $pdf = Join-Path $build ($_.BaseName + '.pdf')
    Copy-Item -LiteralPath $pdf -Destination $applications -Force
    Write-Host "Compilado: applications\$($_.BaseName).pdf"
}
