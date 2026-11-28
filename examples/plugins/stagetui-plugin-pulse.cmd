@echo off
rem Windows can't run the #! script next to this file by itself: this runs it
rem with the Python of your active virtual environment.
python "%~dp0stagetui-plugin-pulse" %*
