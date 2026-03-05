# Locust Chat History

## 1. Установка и настройка
- locust установлен через pip/conda
- Проблема: разные Python окружения (виртуальное vs anaconda)
- Решение: использовать правильное окружение

## 2. Структура проекта
```
locust/
├── locustfile.py
├── requirements.txt
├── .env (credentials)
├── .env.example
├── .gitignore
├── README.md
├── users/
│   ├── __init__.py (загружает .env)
│   ├── authenticated_user.py (базовый класс с авторизацией)
│   └── audit_user.py
└── devices/
    ├── __init__.py
    └── telemetry.py
```

## 3. Credentials в .env
```
API_HOST=https://api.stage2.surfsight.net
API_EMAIL=alex+ordernow@lytx.com
API_PASSWORD=123@Alex!
IMEI=357660103288932
```

## 4. Базовый класс AuthenticatedUser
```python
class AuthenticatedUser(HttpUser):
    abstract = True
    wait_time = between(1, 3)

    def on_start(self):
        response = self.client.post("/v2/authenticate", json={
            "email": API_EMAIL,
            "password": API_PASSWORD
        })
        token = response.json()["data"]["token"]
        self.client.headers.update({"Authorization": f"Bearer {token}"})
```

## 5. Task веса
- @task = @task(1) по умолчанию
- @task(N) — относительная частота вызова
- Формула: вес_задачи / сумма_всех_весов

## 6. Запуск тестов
```bash
# Интерактивный
locust -f locustfile.py --host=https://api.stage2.surfsight.net

# Headless
locust -f locustfile.py --host=https://api.stage2.surfsight.net -u 10 -r 2

# С отчётами
locust -f locustfile.py --host=... --html=report.html --csv=results
```

## 7. Метрики результатов
| Метрика | Описание |
|---------|----------|
| # reqs | Всего запросов |
| # fails | Проваленные запросы |
| Avg | Среднее время (ms) |
| Min/Max | Минимум/максимум |
| req/s | Запросов в секунду |

**Перцентили:**
- 50% — половина запросов быстрее
- 90% — 90% запросов быстрее
- 99% — 99% запросов быстрее

## 8. Гибкие подходы (для разных сценариев)

### Вариант 1: Теги
```python
@task(1, tags=["telemetry"])
def get_telemetry(self):
    ...

@task(tags=["audit"])
def get_audit(self):
    ...
```
Запуск: `locust -f locustfile.py --tags telemetry`

### Вариант 2: Отдельные файлы
- locust_telemetry.py
- locust_audit.py

### Вариант 3: Env переменные
```python
import os
WEIGHT = int(os.getenv("TASK_WEIGHT", "1"))
@task(WEIGHT)
def get_telemetry(self):
    ...
```
Запуск: `TASK_WEIGHT=10 locust -f locustfile.py ...`

## 9. Результаты тестов (пример)
| Endpoint | 50% | 99% |
|----------|-----|-----|
| /v2/audit-logs | 230ms | 690ms |
| /v2/authenticate | 320ms | 410ms |
| /v2/devices/.../telemetry | 5500ms | 6700ms |

**Вывод:** telemetry endpoint медленный (~5.5 сек)
