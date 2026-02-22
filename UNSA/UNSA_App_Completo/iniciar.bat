@echo off
echo ==========================================
echo    INICIANDO UNSA PREP APP...
echo ==========================================
echo.
cd /d "%~dp0"
echo Instalando dependencias (solo si es necesario)...
call npm install
echo.
echo Iniciando servidor de desarrollo...
echo Una vez que cargue, abre http://localhost:3000 en tu navegador.
echo.
npm run dev
pause
