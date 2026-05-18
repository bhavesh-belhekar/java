# Helper to run start1.bat from PowerShell in the project folder E:\java
Set-Location 'E:\java'
if (Test-Path .\start1.bat) {
  Write-Host "Running start1.bat in PowerShell..."
  & "./start1.bat"
} else {
  Write-Host "start1.bat not found in $PWD"
}
Read-Host -Prompt "Press Enter to close"
