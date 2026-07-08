FROM python:3.12-slim

WORKDIR /app

# Сначала зависимости — кешируется отдельно от кода
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Затем весь код (включая assets/ со шрифтами)
COPY . .

# Запуск бота (long polling)
CMD ["python", "bot.py"]
