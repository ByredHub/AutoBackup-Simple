"""
Интерактивный консольный интерфейс для AutoBackup Simple
"""

import os
import sys
import json
from pathlib import Path
from backup_manager import BackupManager
from logger_config import setup_logger


class InteractiveBackup:
    """Интерактивный интерфейс для управления резервным копированием"""
    
    def __init__(self):
        self.config_file = Path('config.json')
        self.config = self.load_config()
        self.logger = None
        
    def load_config(self):
        """Загрузить конфигурацию"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                pass
        return {
            'source': '',
            'destination': '',
            'interval': 30,
            'log_file': 'backup.log'
        }
    
    def save_config(self):
        """Сохранить конфигурацию"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            print("✓ Конфигурация сохранена\n")
        except Exception as e:
            print(f"✗ Ошибка сохранения конфигурации: {e}\n")
    
    def clear_screen(self):
        """Очистить экран"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Вывести заголовок"""
        self.clear_screen()
        print("\n" + "=" * 60)
        print("    🔴 ByRed AutoBackup Simple")
        print("=" * 60)
        print()
    
    def print_menu(self):
        """Вывести главное меню"""
        self.print_header()
        print("╔══════════════════════════════════════════════════════════╗")
        print("║                      ГЛАВНОЕ МЕНЮ                        ║")
        print("╠══════════════════════════════════════════════════════════╣")
        print("║  1. ⚙️  Настроить пути                                   ║")
        print("║  2. 📦 Выполнить резервное копирование (один раз)        ║")
        print("║  3. 🔄 Запустить автоматическое резервное копирование    ║")
        print("║  4. 📊 Просмотреть текущие настройки                     ║")
        print("║  5. 📝 Просмотреть лог                                   ║")
        print("║  6. 🗑️  Очистить состояние                               ║")
        print("║  0. 🚪 Выход                                             ║")
        print("╚══════════════════════════════════════════════════════════╝")
        print()
    
    def setup_paths(self):
        """Настроить пути к папкам"""
        self.print_header()
        print("⚙️  НАСТРОЙКА ПУТЕЙ\n")
        print("─" * 60 + "\n")
        
        # Исходная папка
        print(f"Текущая исходная папка: {self.config['source'] or 'не задана'}")
        source = input("Введите путь к исходной папке (Enter - оставить): ").strip()
        if source:
            if Path(source).exists():
                self.config['source'] = source
                print("✓ Исходная папка обновлена")
            else:
                print("✗ Папка не существует!")
                input("\nНажмите Enter для продолжения...")
                return
        
        # Папка назначения
        print(f"\nТекущая папка для резервных копий: {self.config['destination'] or 'не задана'}")
        destination = input("Введите путь к папке для резервных копий (Enter - оставить): ").strip()
        if destination:
            self.config['destination'] = destination
            print("✓ Папка назначения обновлена")
        
        # Интервал
        print(f"\nТекущий интервал: {self.config['interval']} минут")
        interval = input("Введите интервал в минутах (Enter - оставить): ").strip()
        if interval:
            try:
                self.config['interval'] = int(interval)
                print("✓ Интервал обновлен")
            except ValueError:
                print("✗ Некорректное значение!")
        
        self.save_config()
        input("\nНажмите Enter для продолжения...")
    
    def backup_once(self):
        """Выполнить резервное копирование один раз"""
        if not self.validate_config():
            return
        
        self.print_header()
        print("📦 РЕЗЕРВНОЕ КОПИРОВАНИЕ\n")
        print("─" * 60 + "\n")
        
        self.logger = setup_logger(self.config['log_file'])
        
        print(f"Исходная папка: {self.config['source']}")
        print(f"Папка назначения: {self.config['destination']}\n")
        
        confirm = input("Начать резервное копирование? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Отменено")
            input("\nНажмите Enter для продолжения...")
            return
        
        try:
            backup_manager = BackupManager(
                source=self.config['source'],
                destination=self.config['destination'],
                logger=self.logger
            )
            
            print("\nВыполняется резервное копирование...\n")
            backup_manager.backup_once()
            print("\n✓ Резервное копирование успешно завершено!")
            
        except Exception as e:
            print(f"\n✗ Ошибка: {e}")
        
        input("\nНажмите Enter для продолжения...")
    
    def start_monitoring(self):
        """Запустить автоматическое резервное копирование"""
        if not self.validate_config():
            return
        
        self.print_header()
        print("🔄 АВТОМАТИЧЕСКОЕ РЕЗЕРВНОЕ КОПИРОВАНИЕ\n")
        print("─" * 60 + "\n")
        
        self.logger = setup_logger(self.config['log_file'])
        
        print(f"Исходная папка: {self.config['source']}")
        print(f"Папка назначения: {self.config['destination']}")
        print(f"Интервал: {self.config['interval']} минут\n")
        
        print("Программа будет работать в фоновом режиме.")
        print("Для остановки нажмите Ctrl+C\n")
        
        confirm = input("Запустить мониторинг? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Отменено")
            input("\nНажмите Enter для продолжения...")
            return
        
        try:
            backup_manager = BackupManager(
                source=self.config['source'],
                destination=self.config['destination'],
                logger=self.logger
            )
            
            print("\n" + "╔" + "═" * 58 + "╗")
            print("║  🔄 Мониторинг запущен. Нажмите Ctrl+C для остановки   ║")
            print("╚" + "═" * 58 + "╝\n")
            
            backup_manager.start_monitoring(interval_minutes=self.config['interval'])
            
        except KeyboardInterrupt:
            print("\n\n✓ Мониторинг остановлен")
            input("\nНажмите Enter для продолжения...")
        except Exception as e:
            print(f"\n✗ Ошибка: {e}")
            input("\nНажмите Enter для продолжения...")
    
    def view_settings(self):
        """Просмотреть текущие настройки"""
        self.print_header()
        print("📊 ТЕКУЩИЕ НАСТРОЙКИ\n")
        print("─" * 60 + "\n")
        
        print(f"Исходная папка:        {self.config['source'] or 'не задана'}")
        print(f"Папка назначения:      {self.config['destination'] or 'не задана'}")
        print(f"Интервал:              {self.config['interval']} минут")
        print(f"Файл лога:             {self.config['log_file']}")
        
        # Проверка существования папок
        print("\nСтатус:")
        source_exists = Path(self.config['source']).exists() if self.config['source'] else False
        print(f"  Исходная папка:      {'✓ существует' if source_exists else '✗ не найдена'}")
        
        dest_exists = Path(self.config['destination']).exists() if self.config['destination'] else False
        print(f"  Папка назначения:    {'✓ существует' if dest_exists else '✗ не найдена (будет создана)'}")
        
        # Проверка файла состояния
        state_file = Path('.backup_state.json')
        if state_file.exists():
            try:
                with open(state_file, 'r', encoding='utf-8') as f:
                    state = json.load(f)
                print(f"\nОтслеживается файлов:  {len(state)}")
            except Exception:
                pass
        
        input("\nНажмите Enter для продолжения...")
    
    def view_log(self):
        """Просмотреть лог"""
        self.print_header()
        print("📝 ЛОГ ОПЕРАЦИЙ\n")
        print("─" * 60 + "\n")
        
        log_file = Path(self.config['log_file'])
        
        if not log_file.exists():
            print("Лог-файл не найден")
        else:
            try:
                with open(log_file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                
                # Показываем последние 20 строк
                print(f"Последние {min(20, len(lines))} записей:\n")
                for line in lines[-20:]:
                    print(line.rstrip())
                
                if len(lines) > 20:
                    print(f"\n... и еще {len(lines) - 20} записей")
                    
            except Exception as e:
                print(f"Ошибка чтения лога: {e}")
        
        input("\nНажмите Enter для продолжения...")
    
    def clear_state(self):
        """Очистить файл состояния"""
        self.print_header()
        print("🗑️  ОЧИСТКА СОСТОЯНИЯ\n")
        print("─" * 60 + "\n")
        
        state_file = Path('.backup_state.json')
        
        if not state_file.exists():
            print("Файл состояния не найден")
        else:
            print("Файл состояния содержит информацию об отслеживаемых файлах.")
            print("Очистка приведет к тому, что все файлы будут считаться новыми")
            print("при следующем резервном копировании.\n")
            
            confirm = input("Очистить состояние? (y/n): ").strip().lower()
            if confirm == 'y':
                try:
                    state_file.unlink()
                    print("✓ Состояние очищено")
                except Exception as e:
                    print(f"✗ Ошибка: {e}")
            else:
                print("Отменено")
        
        input("\nНажмите Enter для продолжения...")
    
    def validate_config(self):
        """Проверить корректность конфигурации"""
        if not self.config['source']:
            self.print_header()
            print("✗ Ошибка: не задана исходная папка")
            print("\nПерейдите в настройки (пункт 1) для конфигурации")
            input("\nНажмите Enter для продолжения...")
            return False
        
        if not self.config['destination']:
            self.print_header()
            print("✗ Ошибка: не задана папка назначения")
            print("\nПерейдите в настройки (пункт 1) для конфигурации")
            input("\nНажмите Enter для продолжения...")
            return False
        
        if not Path(self.config['source']).exists():
            self.print_header()
            print(f"✗ Ошибка: исходная папка не найдена")
            print(f"   {self.config['source']}")
            input("\nНажмите Enter для продолжения...")
            return False
        
        return True
    
    def run(self):
        """Запустить интерактивный режим"""
        while True:
            self.print_menu()
            
            choice = input("Выберите пункт меню: ").strip()
            
            if choice == '1':
                self.setup_paths()
            elif choice == '2':
                self.backup_once()
            elif choice == '3':
                self.start_monitoring()
            elif choice == '4':
                self.view_settings()
            elif choice == '5':
                self.view_log()
            elif choice == '6':
                self.clear_state()
            elif choice == '0':
                self.clear_screen()
                print("\n" + "=" * 60)
                print("    🔴 ByRed - Спасибо за использование!")
                print("=" * 60 + "\n")
                sys.exit(0)
            else:
                print("\nНекорректный выбор!")
                input("\nНажмите Enter для продолжения...")


def main():
    """Главная функция"""
    try:
        app = InteractiveBackup()
        app.run()
    except KeyboardInterrupt:
        print("\n\nПрограмма остановлена пользователем")
        sys.exit(0)
    except Exception as e:
        print(f"\nКритическая ошибка: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
