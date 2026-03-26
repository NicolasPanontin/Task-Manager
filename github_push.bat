@echo off
echo ===================================================
echo   Preparando o envio do seu projeto para o GitHub...
echo ===================================================

"C:\Program Files\Git\cmd\git.exe" commit -m "feat: commit inicial do Task Manager (CLI e Web)"
"C:\Program Files\Git\cmd\git.exe" branch -M main

echo.
echo ===================================================
echo   Conectando com o repositorio remoto...
echo ===================================================
"C:\Program Files\Git\cmd\git.exe" remote add origin https://github.com/NicolasPanontin/Task-Manager.git

echo.
echo ===================================================
echo   Enviando os arquivos! (Uma janela pode abrir para login)
echo ===================================================
"C:\Program Files\Git\cmd\git.exe" push -u origin main

echo.
echo ===================================================
echo   Concluido! Pressione qualquer tecla para fechar.
echo ===================================================
pause
