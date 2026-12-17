@echo off
rem Atalho: atualiza a copia do GitLab da ANA a partir do GitHub (precisa da VPN da ANA).
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0sincronizar_gitlab.ps1"
