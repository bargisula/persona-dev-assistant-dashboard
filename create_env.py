#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
環境設定和啟動腳本 - Python 版本
"""

import os
import sys
import subprocess
import platform

def run_command(command, check=True):
    """執行命令行指令"""
    try:
        result = subprocess.run(command, shell=True, check=check, 
                              capture_output=True, text=True, encoding='utf-8')
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"命令執行失敗: {e}")
        return False

def setup_environment():
    """設定開發環境"""
    
    print("=" * 50)
    print("   Persona Dev Assistant Dashboard")
    print("         環境設定 & 啟動")
    print("=" * 50)
    print()
    
    # 檢查 Python 版本
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("❌ 錯誤: 需要 Python 3.8 或更高版本")
        print(f"目前版本: {python_version.major}.{python_version.minor}.{python_version.micro}")
        return False
    
    print(f"✅ Python 版本: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # 檢查虛擬環境
    if not os.path.exists("venv"):
        print("建立虛擬環境...")
        if not run_command("python -m venv venv"):
            print("❌ 虛擬環境建立失敗")
            return False
        print("✅ 虛擬環境建立完成")
    else:
        print("✅ 虛擬環境已存在")
    
    # 啟動虛擬環境的命令
    if platform.system() == "Windows":
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
        python_cmd = "venv\\Scripts\\python"
    else:
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
        python_cmd = "venv/bin/python"
    
    # 檢查 requirements.txt
    if not os.path.exists("requirements.txt"):
        print("❌ 找不到 requirements.txt 檔案")
        return False
    
    # 安裝依賴套件
    print("安裝依賴套件...")
    if not run_command(f"{pip_cmd} install -r requirements.txt"):
        print("⚠️  套件安裝可能有問題，但繼續執行...")
    else:
        print("✅ 依賴套件安裝完成")
    
    # 檢查 .env 檔案
    if not os.path.exists(".env"):
        print("建立 .env 檔案...")
        env_content = """# Groq API 設定
GROQ_API_KEY=your_groq_api_key_here

# 應用程式設定
APP_DEBUG=False
APP_PORT=8501

# 資料庫設定
DB_PATH=data/persona_dev.db
"""
        with open(".env", "w", encoding="utf-8") as f:
            f.write(env_content)
        
        print("⚠️  請編輯 .env 檔案並設定您的 GROQ_API_KEY")
        print()
        input("按 Enter 鍵繼續...")
    else:
        print("✅ .env 檔案已存在")
    
    # 建立必要目錄
    directories = ["data", "logs", "backup"]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
    
    # 檢查 app.py
    if not os.path.exists("app.py"):
        print("❌ 找不到 app.py 檔案")
        return False
    
    print("✅ 環境設定完成")
    print()
    
    return True

def start_application():
    """啟動應用程式"""
    
    print("啟動 Streamlit 應用程式...")
    print("瀏覽器將自動開啟 http://localhost:8501")
    print()
    print("按 Ctrl+C 停止應用程式")
    print("=" * 50)
    print()
    
    # 啟動 Streamlit
    if platform.system() == "Windows":
        streamlit_cmd = "venv\\Scripts\\streamlit run app.py"
    else:
        streamlit_cmd = "venv/bin/streamlit run app.py"
    
    try:
        subprocess.run(streamlit_cmd, shell=True)
    except KeyboardInterrupt:
        print("\n應用程式已停止")
    except Exception as e:
        print(f"啟動失敗: {e}")
        return False
    
    return True

def main():
    """主程式"""
    
    # 檢查是否在正確的目錄
    if not os.path.exists("app.py") and not os.path.exists("requirements.txt"):
        print("❌ 請在包含 app.py 和 requirements.txt 的目錄中執行此腳本")
        input("按 Enter 鍵退出...")
        return
    
    # 設定環境
    if setup_environment():
        # 啟動應用程式
        start_application()
    else:
        print("❌ 環境設定失敗")
    
    input("按 Enter 鍵退出...")

if __name__ == "__main__":
    main()