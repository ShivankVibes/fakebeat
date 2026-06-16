@echo off
:: Forces the working directory to lock on your exact folder path using uniform backslashes
cd /d "ABSOLUTE PATH HERE"
echo ===================================================
echo   HACKATIME / GITHUB SEQUENTIAL MASTER CONTROLLER  
echo ===================================================

:loop
echo [%time%] Running automation script injection...

:: Triggers python directly inside your target execution directory
python fakebeat.py

echo [%time%] Changes synced. Uploading changes to GitHub...
git add index.html
git commit -m "Auto-update index.html"
git push origin main --force

echo ===================================================
echo   Cycle complete. Waiting 10 minutes...
echo ===================================================
:: Waits exactly 10 minutes (600 seconds) before running again
timeout /t 600

goto loop
