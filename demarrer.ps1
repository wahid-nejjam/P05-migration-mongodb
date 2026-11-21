$ErrorActionPreference = "Stop"
Push-Location $PSScriptRoot

try {
    if (-not (Test-Path ".\healthcare_dataset.csv" -PathType Leaf)) {
        throw "Le fichier healthcare_dataset.csv est absent."
    }

    $comptes = @{
        MONGODB_ADMIN_PASSWORD = "admin_projet5"
        MONGODB_PASSWORD = "migration_app"
        MONGODB_READ_PASSWORD = "lecture_app"
    }

    foreach ($variable in $comptes.Keys) {
        $secret = Read-Host "Mot de passe de $($comptes[$variable])" -AsSecureString
        $valeur = [System.Net.NetworkCredential]::new("", $secret).Password
        Set-Item -Path "Env:$variable" -Value $valeur
    }

    docker compose config --quiet
    if ($LASTEXITCODE -ne 0) {
        throw "Configuration Docker Compose invalide"
    }

    docker compose up -d --wait mongodb
    if ($LASTEXITCODE -ne 0) {
        throw "MongoDB n'est pas pret"
    }

    docker compose run --rm --build migration
    if ($LASTEXITCODE -ne 0) {
        throw "La migration a echoue"
    }

    Write-Host "Migration avec Docker Compose : OK"
}
finally {
    Remove-Item Env:MONGODB_ADMIN_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:MONGODB_READ_PASSWORD -ErrorAction SilentlyContinue
    Remove-Variable secret, valeur -ErrorAction SilentlyContinue
    Pop-Location
}
