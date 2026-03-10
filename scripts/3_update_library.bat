@echo off
set "PYTHONHOME=%~dp0..\python311"
set "PYTHONPATH=%PYTHONHOME%\Lib;%PYTHONHOME%\Lib\site-packages"
set PATH=%PYTHONHOME%;%PYTHONHOME%\Scripts;%PATH%

echo 正在更新 markitdown...
"%PYTHONHOME%\python.exe" -m pip install --upgrade markitdown[all]

echo.
echo 更新完成！
pause
