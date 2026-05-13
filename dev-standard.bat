@echo off
chcp 65001 >nul 2>nul
cd /d "%~dp0"

set PORT=8766
set PID_FILE=.server.pid

if "%1"=="stop" goto stop
if "%1"=="status" goto status
goto start

:start
echo =============================================
echo   正在启动 开发标准向导 ...
echo =============================================

:: 检查 Python3
python --version >nul 2>nul
if errorlevel 1 (
    echo 未找到 Python，请先安装 Python3
    echo    下载地址：https://www.python.org/downloads/
    echo    安装时勾选 "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

:: 检查依赖
python -c "import streamlit" >nul 2>nul
if errorlevel 1 (
    echo 首次运行，正在安装依赖（约1-2分钟）...
    pip install streamlit python-docx --quiet
)

:: 检查是否已在运行（用 PID 文件，不扫描端口）
if exist "%PID_FILE%" (
    set /p OLD_PID=<"%PID_FILE%"
    tasklist /FI "PID eq %OLD_PID%" 2>nul | find "%OLD_PID%" >nul 2>&1
    if not errorlevel 1 (
        echo =============================================
        echo   开发标准向导已经在运行中！
        echo   浏览器访问：http://localhost:%PORT%
        echo   进程 PID：%OLD_PID%
        echo =============================================
        start http://localhost:%PORT%
        pause
        exit /b 0
    )
    del "%PID_FILE%" 2>nul
)

:: 启动（后台运行，记录 PID）
start "开发标准向导" /min python -m streamlit run app.py --server.port %PORT% --server.headless true

:: 等待启动并获取 PID
echo 等待服务启动...
set WAITED=0
:wait_loop
timeout /t 1 /nobreak >nul
set /a WAITED+=1
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":%PORT% " ^| findstr "LISTENING"') do (
    echo %%a> "%PID_FILE%"
    goto started
)
if %WAITED% lss 15 goto wait_loop
echo 启动超时，请检查 Python 是否正确安装
pause
exit /b 1

:started
set /p PID=<"%PID_FILE%"
echo.
echo =============================================
echo   启动成功！
echo.
echo   浏览器会自动打开
echo   如果没有自动打开，手动访问：
echo   http://localhost:%PORT%
echo.
echo   关闭方式：双击「停止.bat」
echo =============================================
start http://localhost:%PORT%
pause
exit /b 0

:stop
echo =============================================
echo   正在停止 开发标准向导 ...
echo =============================================
if not exist "%PID_FILE%" (
    echo 开发标准向导未在运行
    echo =============================================
    pause
    exit /b 0
)
set /p PID=<"%PID_FILE%"
tasklist /FI "PID eq %PID%" 2>nul | find "%PID%" >nul 2>&1
if errorlevel 1 (
    del "%PID_FILE%" 2>nul
    echo 进程已不存在，清理完成
    echo =============================================
    pause
    exit /b 0
)
taskkill /PID %PID% /T /F >nul 2>nul
del "%PID_FILE%" 2>nul
echo 已停止 开发标准向导 (PID: %PID%)
echo =============================================
pause
exit /b 0

:status
if not exist "%PID_FILE%" (
    echo 未运行
    pause
    exit /b 0
)
set /p PID=<"%PID_FILE%"
tasklist /FI "PID eq %PID%" 2>nul | find "%PID%" >nul 2>&1
if errorlevel 1 (
    echo 未运行（PID文件残留，已清理）
    del "%PID_FILE%" 2>nul
) else (
    echo 运行中  PID: %PID%  http://localhost:%PORT%
)
pause
