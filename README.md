# CryptoScalper AI

A standalone Windows trading bot for Bitunix futures with multi-timeframe analysis, risk management, and GUI.

## Prerequisites
- Python 3.13 installed
- Git, if cloning repository

## Build Windows Executable

A batch script `build.bat` is provided to create a single-file executable using PyInstaller.

1. Open PowerShell in the project root (`f:\yadix2`).
2. Run:
   ```powershell
   build.bat
   ```
3. After completion, find the executable in the `dist\` folder (e.g., `dist\main.exe`).

## Running the Application

Simply double-click the generated `.exe` or run in PowerShell:
```powershell
.\uild\dist\main.exe
```

## Environment Variables

Create a `.env` file in the project root with your Bitunix API credentials:
```
API_KEY=your_api_key
API_SECRET=your_secret_key
RISK_PERCENTAGE=1.0
```

## Dependencies

Dependencies are bundled in the executable. For development, install with:
```powershell
pip install -r requirements.txt
```
