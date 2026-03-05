# Locust Load Testing Project

## Структура

```
locust/
├── locustfile.py              # точка входа
├── config.ini                 # конфигурация (веса задач, лимиты)
├── Makefile                   # команды запуска
├── requirements.txt           # зависимости
├── README.md                  # документация
├── .env / .env.example        # credentials
├── .gitignore
└── src/
    ├── __init__.py
    ├── config.py              # загрузка конфигурации
    ├── auth.py                # логика авторизации
    ├── user.py                # базовый класс пользователя
    ├── utils.py               # утилиты (request counter)
    ├── audit/
    │   └── __init__.py        # AuditUser
    ├── telemetry/
    │   └── __init__.py        # TelemetryDevice
    └── devices/
        └── __init__.py        # DeviceUser
```

## Установка

```bash
pip install -r requirements.txt
```

## Настройка

1. Скопируйте `.env.example` в `.env` и заполните данные:
```bash
cp .env.example .env
```

2. Отредактируйте `.env`:
```bash
API_HOST=https://api.stage2.surfsight.net
API_EMAIL=your_email@example.com
API_PASSWORD=your_password
IMEI=your_imei
```

## Конфигурация

Редактируйте `config.ini`:

```ini
[tasks]
telemetry_weight = 3
camera_weight = 3
gps_weight = 3
audit_weight = 1

[stop]
max_requests = 100
```

## Запуск

### Интерактивный режим (web UI)
```bash
make run
# или
locust -f locustfile.py
```

Откройте http://localhost:8089

### Headless режим
```bash
make test
# или
locust -f locustfile.py --headless -u 10 -r 2 --run-time 30s
```

### С отчётами
```bash
make report
# или
locust -f locustfile.py --headless -u 10 -r 2 --run-time 30s --html=report.html --csv=results
```

## Доступные команды Make

| Команда | Описание |
|---------|----------|
| `make install` | Установить зависимости |
| `make run` | Запустить web UI |
| `make test` | Запустить тест в headless режиме |
| `make report` | Запустить тест с генерацией отчётов |
| `make clean` | Очистить временные файлы |

## Добавление нового endpoint

1. Создайте файл в соответствующей папке `src/<category>/__init__.py`:

```python
from locust import task
from src.user import BaseUser
from src.config import logger, YOUR_CONFIG

class NewUser(BaseUser):
    
    @task
    def new_endpoint(self):
        self.client.get("/api/your-endpoint")
```

2. Добавьте импорт в `locustfile.py`:

```python
from src.your_category import NewUser
```

## Метрики

| Метрика | Описание |
|---------|----------|
| # reqs | Всего запросов |
| # fails | Проваленные запросы |
| Avg | Среднее время (ms) |
| req/s | Запросов в секунду |

**Перцентили:**
- 50% — половина запросов быстрее
- 90% — 90% запросов быстрее
- 99% — 99% запросов быстрее
