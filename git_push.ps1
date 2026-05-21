$commitMessage = Read-Host "Entrez le message de votre commit (ex: 'fix docker static folder')"

if ([string]::IsNullOrWhiteSpace($commitMessage)) {
    $commitMessage = "Mise à jour automatique du projet"
}

Write-Host "`n[1/3] Ajout des fichiers..." -ForegroundColor Cyan
git add .

Write-Host "[2/3] Création du commit..." -ForegroundColor Cyan
git commit -m $commitMessage

Write-Host "[3/3] Envoi vers GitHub (branche main)..." -ForegroundColor Cyan
git push origin main

Write-Host "`n Tout est en ligne sur GitHub !" -ForegroundColor Green