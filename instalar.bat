
@echo off
title Instalador - Automacao WhatsApp

echo.
echo =====================================
echo   Instalando dependencias do projeto
echo =====================================
echo.

py -m pip install --upgrade pip

echo.
echo Instalando PyAutoGUI...
py -m pip install pyautogui

echo.
echo Instalando Pyperclip...
py -m pip install pyperclip

echo.
echo =====================================
echo   Instalacao concluida!
echo =====================================
echo.

pause