import subprocess
import sys

try:
    # Попытка определить версию Edge
    print("Попытка определить версию Microsoft Edge...")
    
    # Разные возможные пути к Edge
    edge_paths = [
        "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
        "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
        "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",  # Chrome использует тот же движок
        ""  # Пустой путь для проверки через системные команды
    ]
    
    for path in edge_paths:
        try:
            if path:
                print(f"Проверка пути: {path}")
                result = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=5)
            else:
                # Попытка через PowerShell
                print("Проверка через PowerShell...")
                result = subprocess.run([
                    "powershell", 
                    "Get-ItemProperty", 
                    "HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\App Paths\\msedge.exe", 
                    "-Name", 
                    "(Default)"
                ], capture_output=True, text=True, timeout=5)
                
            if result.returncode == 0:
                version_output = result.stdout.strip()
                print(f"Успешно получена информация:")
                print(f"Код возврата: {result.returncode}")
                print(f"Вывод: {version_output}")
                print(f"Ошибки: {result.stderr}")
                
                # Извлечение версии
                if "Microsoft Edge" in version_output or "Google Chrome" in version_output:
                    version = version_output.split()[-1]
                    print(f"Версия браузера: {version}")
                    break
                elif "(Default)" in version_output:
                    # Парсинг вывода PowerShell
                    for line in version_output.split('\n'):
                        if "(Default)" in line:
                            edge_path = line.split()[-1]
                            print(f"Найден путь к Edge: {edge_path}")
                            # Получение версии через file version
                            try:
                                result = subprocess.run([
                                    "powershell",
                                    "(Get-Item '", edge_path, "').VersionInfo.FileVersion"
                                ], capture_output=True, text=True, timeout=5)
                                if result.returncode == 0:
                                    version = result.stdout.strip()
                                    print(f"Версия браузера: {version}")
                                    break
                            except:
                                pass
                
        except Exception as e:
            print(f"Ошибка при проверке пути {path}: {e}")
            
except Exception as e:
    print(f"Общая ошибка: {e}")
    
# Проверка установленных программ через PowerShell
print("\nПроверка установленных программ через PowerShell...")
try:
    result = subprocess.run([
        "powershell",
        "Get-ItemProperty",
        "HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*",
        "|",
        "Select-Object",
        "DisplayName,DisplayVersion",
        "|",
        "Where-Object",
        "{$_.DisplayName -like '*Edge*'}"
    ], capture_output=True, text=True, timeout=10)
    
    if result.returncode == 0:
        print("Установленные программы с 'Edge' в названии:")
        print(result.stdout)
    else:
        print("Не удалось получить список программ:")
        print(f"Код возврата: {result.returncode}")
        print(f"Ошибки: {result.stderr}")
        
except Exception as e:
    print(f"Ошибка при выполнении PowerShell команды: {e}")