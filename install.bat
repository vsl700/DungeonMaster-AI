@echo off
python -m venv .venv || pause && exit
call .venv\Scripts\activate || pause && exit
pip install -r requirements.txt || pause && exit

echo.
echo.
echo.
echo Installation was successful!
pause