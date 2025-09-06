#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
除錯和修復安裝問題
"""

import os
import sys
import subprocess
import platform

def run_command_with_output(command):
    """執行命令並顯示輸出"""
    try:
        print(f"執行命令: {command}")
        result = subprocess.run(command, shell=True, capture_output=True, text=True, encoding='utf-8')
        
        if result.stdout:
            print("輸出:")
            print(result.stdout)
        
        if result.stderr:
            print("錯誤:")
            print(result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        print(f"命令執行異常: {e}")
        return False

def check_and_fix_installation():
    """檢查並修復安裝問題"""
    
    print("=" * 60)
    print("   安裝問題診斷與修復")
    print("=" * 60)
    print()
    
    # 檢查當前目錄
    print(f"當前目錄: {os.getcwd()}")
    print(f"Python 版本: {sys.version}")
    print()
    
    # 檢查 requirements.txt 內容
    if os.path.exists("requirements.txt"):
        print("requirements.txt 內容:")
        with open("requirements.txt", "r", encoding="utf-8") as f:
            content = f.read()
            print(content)
        print()
    else:
        print("❌ requirements.txt 不存在，建立基本版本...")
        basic_requirements = """streamlit>=1.28.0
groq>=0.4.1
pandas>=2.0.0
python-dotenv>=1.0.0"""
        
        with open("requirements.txt", "w", encoding="utf-8") as f:
            f.write(basic_requirements)
        print("✅ 已建立基本 requirements.txt")
        print()
    
    # 升級 pip
    print("升級 pip...")
    if platform.system() == "Windows":
        pip_cmd = "venv\\Scripts\\python -m pip install --upgrade pip"
    else:
        pip_cmd = "venv/bin/python -m pip install --upgrade pip"
    
    run_command_with_output(pip_cmd)
    print()
    
    # 逐個安裝套件
    packages = [
        "streamlit>=1.28.0",
        "groq>=0.4.1", 
        "pandas>=2.0.0",
        "python-dotenv>=1.0.0"
    ]
    
    if platform.system() == "Windows":
        python_cmd = "venv\\Scripts\\python"
        pip_base = "venv\\Scripts\\python -m pip"
    else:
        python_cmd = "venv/bin/python"
        pip_base = "venv/bin/python -m pip"
    
    print("逐個安裝套件...")
    failed_packages = []
    
    for package in packages:
        print(f"\n安裝 {package}...")
        install_cmd = f"{pip_base} install {package}"
        
        if not run_command_with_output(install_cmd):
            failed_packages.append(package)
            print(f"❌ {package} 安裝失敗")
        else:
            print(f"✅ {package} 安裝成功")
    
    print()
    
    # 檢查 streamlit 是否可用
    print("檢查 Streamlit 安裝...")
    check_cmd = f"{python_cmd} -c \"import streamlit; print('Streamlit version:', streamlit.__version__)\""
    
    if run_command_with_output(check_cmd):
        print("✅ Streamlit 安裝正確")
    else:
        print("❌ Streamlit 安裝有問題，嘗試重新安裝...")
        reinstall_cmd = f"{pip_base} uninstall streamlit -y && {pip_base} install streamlit"
        run_command_with_output(reinstall_cmd)
    
    print()
    
    # 列出已安裝的套件
    print("已安裝的套件:")
    list_cmd = f"{pip_base} list"
    run_command_with_output(list_cmd)
    
    print()
    
    if failed_packages:
        print("❌ 以下套件安裝失敗:")
        for pkg in failed_packages:
            print(f"  - {pkg}")
        print()
        print("建議解決方案:")
        print("1. 檢查網路連線")
        print("2. 更新 pip: python -m pip install --upgrade pip")
        print("3. 清除 pip 快取: pip cache purge")
        print("4. 使用國內鏡像: pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ <package>")
        return False
    else:
        print("✅ 所有套件安裝成功")
        return True

def create_simple_launcher():
    """建立簡單的啟動腳本"""
    
    if platform.system() == "Windows":
        launcher_content = """@echo off
echo Starting Persona Dev Assistant Dashboard...

call venv\\Scripts\\activate

if not exist "app.py" (
    echo Error: app.py not found
    pause
    exit /b 1
)

echo Starting Streamlit...
venv\\Scripts\\python -m streamlit run app.py

pause
"""
        with open("launch.bat", "w", encoding="ascii") as f:
            f.write(launcher_content)
        print("✅ 建立了 launch.bat 啟動腳本")
    
    # 建立 Python 啟動腳本
    python_launcher = """#!/usr/bin/env python3
import subprocess
import sys
import os

if not os.path.exists("app.py"):
    print("Error: app.py not found")
    sys.exit(1)

if os.name == 'nt':  # Windows
    streamlit_cmd = ["venv\\\\Scripts\\\\python", "-m", "streamlit", "run", "app.py"]
else:  # Unix/Linux
    streamlit_cmd = ["venv/bin/python", "-m", "streamlit", "run", "app.py"]

try:
    subprocess.run(streamlit_cmd)
except KeyboardInterrupt:
    print("\\nApplication stopped")
except Exception as e:
    print(f"Error: {e}")
"""
    
    with open("launch.py", "w", encoding="utf-8") as f:
        f.write(python_launcher)
    print("✅ 建立了 launch.py 啟動腳本")

def test_streamlit():
    """測試 Streamlit 是否能正常啟動"""
    
    print("測試 Streamlit...")
    
    if platform.system() == "Windows":
        test_cmd = "venv\\Scripts\\python -m streamlit version"
    else:
        test_cmd = "venv/bin/python -m streamlit version"
    
    if run_command_with_output(test_cmd):
        print("✅ Streamlit 可以正常執行")
        return True
    else:
        print("❌ Streamlit 執行有問題")
        return False

def main():
    """主程式"""
    
    # 檢查並修復安裝
    if check_and_fix_installation():
        # 測試 Streamlit
        if test_streamlit():
            # 建立啟動腳本
            create_simple_launcher()
            
            print()
            print("=" * 60)
            print("修復完成！")
            print("=" * 60)
            print()
            print("現在你可以使用以下方式啟動應用程式:")
            if platform.system() == "Windows":
                print("1. 執行 launch.bat")
                print("2. 或執行 python launch.py")
            else:
                print("執行 python launch.py")
            print()
            
            # 詢問是否要立即啟動
            choice = input("是否要現在啟動應用程式? (y/n): ").strip().lower()
            if choice == 'y':
                if os.path.exists("app.py"):
                    print("啟動應用程式...")
                    if platform.system() == "Windows":
                        launch_cmd = "venv\\Scripts\\python -m streamlit run app.py"
                    else:
                        launch_cmd = "venv/bin/python -m streamlit run app.py"
                    
                    try:
                        subprocess.run(launch_cmd, shell=True)
                    except KeyboardInterrupt:
                        print("\n應用程式已停止")
                else:
                    print("❌ 找不到 app.py 檔案")
        else:
            print("❌ Streamlit 測試失敗，請手動檢查")
    else:
        print("❌ 安裝修復失敗，請檢查錯誤訊息")
    
    input("按 Enter 鍵退出...")

if __name__ == "__main__":
    main()