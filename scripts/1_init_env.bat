@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0\.."

echo ========================================================
echo        MarkItDown 环境初始化与依赖安装
echo ========================================================
echo.

set "PY_DIR=python311"
set "PY_URL=https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip"
set "PIP_URL=https://bootstrap.pypa.io/get-pip.py"

:: 1. 检查环境是否已存在
if exist "%PY_DIR%\python.exe" (
    echo [检查] %PY_DIR% 环境已存在，准备检查依赖...
    goto :INSTALL_DEPS
)

:: 2. 下载 Python 嵌入版 (3.11.9 - 64bit)
echo [1/5] 正在下载 Python 3.11 (64-bit) 嵌入版...
powershell -Command "Invoke-WebRequest -Uri '%PY_URL%' -OutFile 'python311.zip'"
if not exist "python311.zip" (
    echo [错误] 下载失败，请检查网络。
    pause
    exit /b
)

:: 3. 解压
echo [2/5] 正在解压...
powershell -Command "Expand-Archive -Path 'python311.zip' -DestinationPath '%PY_DIR%' -Force"
del python311.zip

:: 4. 修正 ._pth 文件以支持 pip
echo [3/5] 正在配置环境路径...
set "PTH_FILE=%PY_DIR%\python311._pth"
powershell -Command "if (Test-Path '%PTH_FILE%') { (Get-Content '%PTH_FILE%') -replace '#import site', 'import site' | Set-Content '%PTH_FILE%' } else { echo 'Warning: .pth file not found at %PTH_FILE%' }"

:: 5. 安装 pip
echo [4/5] 正在安装 pip...
if not exist "%PY_DIR%\Scripts\pip.exe" (
    powershell -Command "Invoke-WebRequest -Uri '%PIP_URL%' -OutFile 'get-pip.py'"
    "%PY_DIR%\python.exe" get-pip.py --no-warn-script-location --no-cache-dir
    del get-pip.py
)

:INSTALL_DEPS
echo [5/5] 正在安装依赖库 (markitdown, wxPython, numpy)...
"%PY_DIR%\python.exe" -m pip install --no-cache-dir wheel setuptools numpy
"%PY_DIR%\python.exe" -m pip install --no-cache-dir --upgrade pip

echo 安装 markitdown...
"%PY_DIR%\python.exe" -m pip install markitdown[all]

echo 安装 wxPython...
"%PY_DIR%\python.exe" -m pip install wxPython --pre -f https://extras.wxpython.org/wxPython4/extras/

echo.
echo ========================================================
echo [成功] 环境部署与依赖安装完成！
echo ========================================================
pause