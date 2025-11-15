"""
Конфигурация системы логирования
"""

import logging
from pathlib import Path


def setup_logger(log_file: str = 'backup.log'):
    """
    Настроить систему логирования
    
    Args:
        log_file: Путь к файлу лога
        
    Returns:
        Настроенный объект логгера
    """
    # Создаем логгер
    logger = logging.getLogger('AutoBackup')
    logger.setLevel(logging.INFO)
    
    # Очищаем существующие обработчики
    logger.handlers.clear()
    
    # Формат логов
    log_format = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Обработчик для файла
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(log_format)
    logger.addHandler(file_handler)
    
    # Обработчик для консоли
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(log_format)
    logger.addHandler(console_handler)
    
    return logger
