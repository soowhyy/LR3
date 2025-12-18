import os
import subprocess
import sys
import platform
from pathlib import Path

def get_system_info():
    """Получение информации о системе"""
    print("=" * 50)
    print("Выполнили: Коцуба Иноземцев")
    print("=" * 50)
    
    # Системный вызов - получение информации о системе
    print("\n1. Информация о системе:")
    print(f"   ОС: {platform.system()} {platform.release()}")
    print(f"   Архитектура: {platform.machine()}")
    print(f"   Процессор: {platform.processor()}")
    print(f"   Python: {platform.python_version()}")

def list_documents_directory():
    """Вывод содержимого каталога Documents"""
    print("\n2. Содержимое каталога Documents:")
    print("-" * 40)
    
    # Определяем путь к Documents
    username = os.getenv('USERNAME') or os.getenv('USER')
    if platform.system() == 'Windows':
        documents_path = Path(f"C:/Users/{username}/Documents")
    else:
        documents_path = Path.home() / "Documents"
    
    if not documents_path.exists():
        print(f"   Каталог не найден: {documents_path}")
        return
    
    try:
        items = list(documents_path.iterdir())
        if not items:
            print("   Каталог пуст")
            return
            
        # Сортируем: сначала директории, потом файлы
        dirs = sorted([item for item in items if item.is_dir()])
        files = sorted([item for item in items if item.is_file()])
        
        for directory in dirs:
            print(f"   📁 {directory.name}")
        
        for file in files:
            size = file.stat().st_size
            size_str = f"({size:,} байт)" if size < 1024*1024 else f"({size//1024:,} KB)"
            print(f"   📄 {file.name} {size_str}")
            
        print(f"\n   Всего: {len(dirs)} папок, {len(files)} файлов")
        
    except PermissionError:
        print("   Ошибка: Нет доступа к каталогу")
    except Exception as e:
        print(f"   Ошибка: {e}")

def run_console_command():
    """Запуск консольной команды"""
    print("\n3. Запуск системной команды (dir/ls):")
    print("-" * 40)
    
    try:
        if platform.system() == 'Windows':
            result = subprocess.run(['cmd', '/c', 'dir', os.path.expanduser('~\\Documents')], 
                                  capture_output=True, text=True, encoding='cp866')
        else:
            result = subprocess.run(['ls', '-la', os.path.expanduser('~/Documents')], 
                                  capture_output=True, text=True)
        
        if result.returncode == 0:
            print(result.stdout[:500] + "..." if len(result.stdout) > 500 else result.stdout)
        else:
            print(f"   Ошибка выполнения команды: {result.stderr}")
            
    except Exception as e:
        print(f"   Ошибка: {e}")

def main():
    """Главная функция"""
    print("\n" + "="*60)
    print("ПРОГРАММА: Системный вызов и анализ каталога Documents")
    print("="*60)
    
    # Выполняем системный вызов
    get_system_info()
    
    # Анализируем каталог Documents
    list_documents_directory()
    
    # Запускаем консольную команду
    run_console_command()
    
    # Завершение программы
    print("\n" + "="*60)
    input("Нажмите Enter для выхода...")

if __name__ == "__main__":
    main()