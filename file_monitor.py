"""
Модуль для мониторинга изменений в файлах
"""

import json
from pathlib import Path
from datetime import datetime


class FileMonitor:
    """Класс для отслеживания изменений в файлах"""
    
    def __init__(self, source_path: Path, logger):
        """
        Инициализация монитора файлов
        
        Args:
            source_path: Путь к отслеживаемой папке
            logger: Объект логгера
        """
        self.source_path = source_path
        self.logger = logger
        self.state_file = Path('.backup_state.json')
        self.file_states = self._load_state()
    
    def get_changed_files(self):
        """
        Получить список новых или измененных файлов
        
        Returns:
            Список путей к файлам, которые нужно скопировать
        """
        changed_files = []
        current_files = {}
        
        # Сканируем все файлы в исходной папке
        for file_path in self.source_path.rglob('*'):
            if file_path.is_file():
                # Пропускаем служебные файлы
                if file_path.name.startswith('.'):
                    continue
                
                # Получаем информацию о файле
                file_info = self._get_file_info(file_path)
                relative_path = str(file_path.relative_to(self.source_path))
                current_files[relative_path] = file_info
                
                # Проверяем, изменился ли файл
                if self._is_file_changed(relative_path, file_info):
                    changed_files.append(file_path)
        
        # Обновляем состояние
        self.file_states = current_files
        self._save_state()
        
        return changed_files
    
    def _get_file_info(self, file_path: Path):
        """
        Получить информацию о файле
        
        Args:
            file_path: Путь к файлу
            
        Returns:
            Словарь с информацией о файле
        """
        stat = file_path.stat()
        return {
            'size': stat.st_size,
            'mtime': stat.st_mtime,
            'last_checked': datetime.now().isoformat()
        }
    
    def _is_file_changed(self, relative_path: str, current_info: dict):
        """
        Проверить, изменился ли файл
        
        Args:
            relative_path: Относительный путь к файлу
            current_info: Текущая информация о файле
            
        Returns:
            True, если файл новый или изменился
        """
        if relative_path not in self.file_states:
            # Новый файл
            return True
        
        old_info = self.file_states[relative_path]
        
        # Проверяем размер и время модификации
        if (old_info['size'] != current_info['size'] or 
            old_info['mtime'] != current_info['mtime']):
            return True
        
        return False
    
    def _load_state(self):
        """Загрузить состояние файлов из файла"""
        if not self.state_file.exists():
            return {}
        
        try:
            with open(self.state_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            self.logger.warning(f"Не удалось загрузить состояние файлов: {e}")
            return {}
    
    def _save_state(self):
        """Сохранить состояние файлов в файл"""
        try:
            with open(self.state_file, 'w', encoding='utf-8') as f:
                json.dump(self.file_states, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self.logger.error(f"Не удалось сохранить состояние файлов: {e}")
