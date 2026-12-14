@echo off
title Instalador - Automacao WhatsApp

echo.
echo =====================================
echo   Instalando dependencias do projeto
echo =====================================
echo.

python -m pip install --upgrade pip

echo.
echo Instalando PyAutoGUI...
python -m pip install pyautogui

echo.
echo Instalando Pyperclip...
python -m pip install pyperclip

echo.
echo =====================================
echo   Instalacao concluida!
echo =====================================
echo.

pause