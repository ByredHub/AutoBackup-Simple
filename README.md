<div align="center">

# 🔴 ByRed AutoBackup Simple

### Простая и надежная утилита для резервного копирования на Windows

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)

</div>

---

## ✨ Возможности

🔸 **Умный мониторинг** — отслеживание новых и измененных файлов  
🔸 **Автоматизация** — резервное копирование по расписанию  
🔸 **Простота** — интерактивный интерфейс без сложных настроек  
🔸 **Логирование** — детальная история всех операций  

---

## 🚀 Быстрый старт

```bash
git clone https://github.com/ByredHub/AutoBackup-Simple.git
cd AutoBackup-Simple
python interactive.py
```

## 📖 Использование

### 🎯 Интерактивный режим

Запустите программу и следуйте подсказкам в меню:

```bash
python interactive.py
```

**Доступные функции:**
- ⚙️ Настройка путей к папкам
- 📦 Однократное резервное копирование
- 🔄 Автоматический режим с интервалом
- 📊 Просмотр настроек и статистики
- 📝 Просмотр логов операций

### 💻 Режим командной строки

```bash
# Однократное копирование
python main.py --source "C:\Documents" --destination "D:\Backup" --once

# Автоматический режим (каждые 30 минут)
python main.py --source "C:\Documents" --destination "D:\Backup"

# Настройка интервала
python main.py --source "C:\Documents" --destination "D:\Backup" --interval 15
```

---

## 🛠️ Как это работает

```mermaid
graph LR
    A[Сканирование] --> B[Сравнение]
    B --> C[Копирование]
    C --> D[Логирование]
```

1. **Сканирование** — проверка файлов в исходной папке
2. **Сравнение** — определение новых и измененных файлов
3. **Копирование** — сохранение в папку назначения
4. **Логирование** — запись всех операций

---

## 📋 Требования

- Python 3.7+
- Windows 10/11

---

<div align="center">

## 📄 Лицензия

MIT License

**Сделано с ❤️ by [ByRed](https://github.com/ByredHub)**

[⭐ Поставьте звезду](https://github.com/ByredHub/AutoBackup-Simple) • [🐛 Сообщить об ошибке](https://github.com/ByredHub/AutoBackup-Simple/issues)

</div>
