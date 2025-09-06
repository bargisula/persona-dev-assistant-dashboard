@echo off
echo ========================================
echo   Persona Dev Assistant Dashboard
echo ========================================
echo.

REM 檢查是否存在虛擬環境
if not exist "venv" (
    echo 建立虛擬環境...
    python -m venv venv
    if errorlevel 1 (
        echo 錯誤：無法建立虛擬環境，請確認已安裝 Python
        pause
        exit /b 1
    )
)

REM 激活虛擬環境
echo 激活虛擬環境...
call venv\Scripts\activate

REM 檢查是否存在 requirements.txt
if not exist "requirements.txt" (
    echo 錯誤：找不到 requirements.txt 檔案
    pause
    exit /b 1
)

REM 安裝依賴套件
echo 安裝依賴套件...
pip install -r requirements.txt
if errorlevel 1 (
    echo 警告：套件安裝可能有問題，但繼續執行...
)

REM 檢查是否存在 .env 檔案
if not exist ".env" (
    echo 建立 .env 檔案...
    echo # Groq API 設定 > .env
    echo GROQ_API_KEY=your_groq_api_key_here >> .env
    echo.
    echo 注意：請編輯 .env 檔案並設定您的 GROQ_API_KEY
    echo.
)

REM 建立必要的目錄
if not exist "data" mkdir data
if not exist "logs" mkdir logs

REM 檢查是否存在 app.py
if not exist "app.py" (
    echo 錯誤：找不到 app.py 檔案
    pause
    exit /b 1
)

echo.
echo 啟動 Streamlit 應用程式...
echo 瀏覽器將自動開啟 http://localhost:8501
echo.
echo 按 Ctrl+C 停止應用程式
echo ========================================

REM 啟動 Streamlit 應用程式
streamlit run app.py

REM 保持視窗開啟
echo.
echo 應用程式已關閉
pause