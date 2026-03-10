@echo off
set "PYTHONHOME=%~dp0..\python311"
set "PYTHONPATH=%PYTHONHOME%\Lib;%PYTHONHOME%\Lib\site-packages"
set PATH=%PYTHONHOME%;%PYTHONHOME%\Scripts;%PATH%
start "" "%PYTHONHOME%\pythonw.exe" "%~dp0..\markitdown_gui.py"
exit
