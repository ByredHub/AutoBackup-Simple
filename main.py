"""
AutoBackup Simple - Утилита для автоматического резервного копирования

Основные возможности:
- Мониторинг указанных папок
- Автоматическое копирование новых и измененных файлов
- Ведение лога операций
- Режимы работы: однократный (--once) и фоновый (периодический)
"""

import argparse
import sys
from pathlib import Path
from backup_manager import BackupManager
from logger_config import setup_logger


def parse_arguments():
    """Парсинг аргументов командной строки"""
    parser = argparse.ArgumentParser(
        description='AutoBackup Simple - Утилита для автоматического резервного копирования'
    )
    
    parser.add_argument(
        '--source',
        type=str,
        required=True,
        help='Путь к исходной папке для резервного копирования'
    )
    
    parser.add_argument(
        '--destination',
        type=str,
        required=True,
        help='Путь к папке для хранения резервных копий'
    )
    
    parser.add_argument(
        '--once',
        action='store_true',
        help='Выполнить резервное копирование один раз и завершить работу'
    )
    
    parser.add_argument(
        '--interval',
        type=int,
        default=30,
        help='Интервал между резервными копированиями в минутах (по умолчанию: 30)'
    )
    
    parser.add_argument(
        '--log-file',
        type=str,
        default='backup.log',
        help='Путь к файлу лога (по умолчанию: backup.log)'
    )
    
    return parser.parse_args()


def main():
    """Главная функция программы"""
    args = parse_arguments()
    
    # Настройка логирования
    logger = setup_logger(args.log_file)
    
    # Проверка существования исходной папки
    source_path = Path(args.source)
    if not source_path.exists():
        logger.error(f"Исходная папка не найдена: {args.source}")
        sys.exit(1)
    
    # Создание менеджера резервного копирования
    backup_manager = BackupManager(
        source=args.source,
        destination=args.destination,
        logger=logger
    )
    
    try:
        if args.once:
            # Однократное резервное копирование
            logger.info("Запуск однократного резервного копирования...")
            backup_manager.backup_once()
            logger.info("Резервное копирование завершено")
        else:
            # Периодическое резервное копирование
            logger.info(f"Запуск фонового режима с интервалом {args.interval} минут...")
            backup_manager.start_monitoring(interval_minutes=args.interval)
    except KeyboardInterrupt:
        logger.info("Программа остановлена пользователем")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
