"""
Менеджер резервного копирования
"""

import shutil
import time
from pathlib import Path
from datetime import datetime
from file_monitor import FileMonitor


class BackupManager:
    """Класс для управления процессом резервного копирования"""
    
    def __init__(self, source: str, destination: str, logger):
        """
        Инициализация менеджера резервного копирования
        
        Args:
            source: Путь к исходной папке
            destination: Путь к папке для резервных копий
            logger: Объект логгера
        """
        self.source = Path(source)
        self.destination = Path(destination)
        self.logger = logger
        self.file_monitor = FileMonitor(self.source, logger)
        
        # Создаем папку для резервных копий, если она не существует
        self.destination.mkdir(parents=True, exist_ok=True)
        
    def backup_once(self):
        """Выполнить резервное копирование один раз"""
        self.logger.info(f"Начало резервного копирования: {self.source} -> {self.destination}")
        
        files_to_backup = self.file_monitor.get_changed_files()
        
        if not files_to_backup:
            self.logger.info("Нет файлов для резервного копирования")
            return
        
        copied_count = 0
        failed_count = 0
        
        for file_path in files_to_backup:
            try:
                self._copy_file(file_path)
                copied_count += 1
            except Exception as e:
                self.logger.error(f"Ошибка при копировании {file_path}: {e}")
                failed_count += 1
        
        self.logger.info(
            f"Резервное копирование завершено. "
            f"Скопировано файлов: {copied_count}, ошибок: {failed_count}"
        )
        
    def start_monitoring(self, interval_minutes: int):
        """
        Запустить периодическое резервное копирование
        
        Args:
            interval_minutes: Интервал между резервными копированиями в минутах
        """
        interval_seconds = interval_minutes * 60
        
        self.logger.info(
            f"Мониторинг запущен. Интервал: {interval_minutes} минут"
        )
        
        while True:
            try:
                self.backup_once()
                self.logger.info(f"Следующее резервное копирование через {interval_minutes} минут")
                time.sleep(interval_seconds)
            except KeyboardInterrupt:
                raise
            except Exception as e:
                self.logger.error(f"Ошибка в цикле мониторинга: {e}")
                time.sleep(interval_seconds)
    
    def _copy_file(self, file_path: Path):
        """
        Копировать файл в папку резервных копий
        
        Args:
            file_path: Путь к файлу для копирования
        """
        # Вычисляем относительный путь от исходной папки
        relative_path = file_path.relative_to(self.source)
        
        # Создаем путь к файлу назначения
        dest_file = self.destination / relative_path
        
        # Создаем подпапки, если необходимо
        dest_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Копируем файл
        shutil.copy2(file_path, dest_file)
        
        self.logger.info(f"Скопирован: {relative_path}")
