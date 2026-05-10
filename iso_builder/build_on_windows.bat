@echo off
echo =======================================================
echo    QuantumLite AI OS - Docker ISO Builder (Windows)
echo =======================================================
echo.
echo Make sure Docker Desktop is running before continuing!
echo.
pause

echo.
echo Building the Docker builder image...
docker build -t quantumlite-iso-builder .

echo.
echo Generating the ISO image (This will take a while)...
REM We map the current directory's /output folder to catch the ISO file
mkdir output 2>nul
docker run --rm --privileged -v "%cd%\output:/output" quantumlite-iso-builder

echo.
echo =======================================================
echo ISO Build Complete! 
echo Look inside the 'output' folder for your .iso file.
echo =======================================================
pause
