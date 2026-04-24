@echo off
setlocal

set "PROJECT_ROOT=%~dp0"
set "BACKEND_DIR=%PROJECT_ROOT%backend"
set "PROJECT_VENV_PYTHON=%PROJECT_ROOT%.venv\Scripts\python.exe"
set "FALLBACK_PYTHON=%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
set "PYTHON_EXE="
set "PROJECT_URL=http://127.0.0.1:8000/login?next=/dashboard"
set "HEALTH_URL=http://127.0.0.1:8000/api/health"
set "STDOUT_LOG=%BACKEND_DIR%\server.out.log"
set "STDERR_LOG=%BACKEND_DIR%\server.err.log"
set "TOOL_CONFIG=%BACKEND_DIR%\tool_paths.json"

if exist "%PROJECT_VENV_PYTHON%" (
  set "PYTHON_EXE=%PROJECT_VENV_PYTHON%"
) else if exist "%FALLBACK_PYTHON%" (
  set "PYTHON_EXE=%FALLBACK_PYTHON%"
)

if not defined PYTHON_EXE (
  echo Python was not found in either of these locations:
  echo   %PROJECT_VENV_PYTHON%
  echo   %FALLBACK_PYTHON%
  echo Create the project virtual environment or update start_project.bat with the correct interpreter path.
  exit /b 1
)

if not exist "%BACKEND_DIR%" (
  echo Backend directory not found: %BACKEND_DIR%
  exit /b 1
)

echo Starting Digital Forensics Platform...
echo Using Python: %PYTHON_EXE%
echo URL: %PROJECT_URL%
echo Dashboard: http://127.0.0.1:8000/dashboard
echo Refreshing forensic tool inventory...
"%PYTHON_EXE%" "%BACKEND_DIR%\configure_tools.py"
if exist "%TOOL_CONFIG%" (
  echo Tool inventory: %TOOL_CONFIG%
)
echo Checking for an existing listener on port 8000...

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$existing = Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty OwningProcess; if ($existing) { Write-Host ('Stopping old process on port 8000: ' + $existing); Stop-Process -Id $existing -Force };"

echo Launching backend server in the background...
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$stdout = '%STDOUT_LOG%'; $stderr = '%STDERR_LOG%'; $proc = Start-Process -FilePath '%PYTHON_EXE%' -ArgumentList 'main.py','--serve' -WorkingDirectory '%BACKEND_DIR%' -RedirectStandardOutput $stdout -RedirectStandardError $stderr -WindowStyle Hidden -PassThru; Write-Host ('Backend process PID: ' + $proc.Id)"

echo Waiting for backend health check...
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$ready = $false; for ($i = 0; $i -lt 30; $i++) { try { $response = Invoke-WebRequest -UseBasicParsing '%HEALTH_URL%' -TimeoutSec 2; if ($response.StatusCode -eq 200) { $ready = $true; break } } catch { Start-Sleep -Seconds 1 } }; if (-not $ready) { Write-Host 'Backend did not become healthy on port 8000.'; exit 1 }"

if errorlevel 1 (
  echo Failed to start the project cleanly. Check:
  echo   %STDOUT_LOG%
  echo   %STDERR_LOG%
  exit /b 1
)

echo Backend is healthy. Opening browser...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Process '%PROJECT_URL%'"
echo You can close this launcher window. The backend will keep running in the background.

endlocal
