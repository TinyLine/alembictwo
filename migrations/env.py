import asyncio  # Імпорт для роботи з асинхронністю
from logging.config import fileConfig  # Імпорт для налаштування логування


from sqlalchemy import pool  # Імпорт пулу з’єднань
from sqlalchemy.engine import Connection  # Імпорт класу з’єднання SQLAlchemy
from sqlalchemy.ext.asyncio import async_engine_from_config  # Асинхронний рушій SQLAlchemy


from alembic import context  # Контекст Alembic для міграцій
from sqlmodel import SQLModel  # Імпорт SQLModel для метаданих
from app.models import Animal # Імпортуємо свої моделі, щоб Alembic міг бачити метадані


# Отримуємо конфігурацію Alembic з alembic.ini
config = context.config


# Налаштування логування з конфігураційного файлу
fileConfig(config.config_file_name)


# Вказуємо метадані SQLModel для автогенерації міграцій
target_metadata = SQLModel.metadata




def do_run_migrations(connection: Connection):
    """
    Виконує міграції в синхронному режимі, приймаючи підключення.
    """
    context.configure(connection=connection, target_metadata=target_metadata)


    with context.begin_transaction():
        context.run_migrations()




def run_migrations_online():
    """
    Запускає міграції в онлайн режимі з асинхронним двигуном.
    """
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section),  # Беремо налаштування з конфігурації
        prefix="sqlalchemy.",  # Префікс для параметрів
        poolclass=pool.NullPool,  # Використовуємо NullPool (без пулінгу)
    )


    async def async_run_migrations():
        # Асинхронно підключаємось до бази
        async with connectable.connect() as connection:
            # Виконуємо синхронні міграції через run_sync у асинхронному контексті
            await connection.run_sync(do_run_migrations)


    # Запускаємо асинхронну функцію з синхронного коду
    asyncio.run(async_run_migrations())




if context.is_offline_mode():
    # Якщо ми у "offline" режимі (генерація SQL скриптів без підключення)
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),  # БД URL з конфігурації
        target_metadata=target_metadata,  # Метадані моделей
        literal_binds=True,  # Вставляти значення в запит
        dialect_opts={"paramstyle": "named"},  # Стиль параметрів
    )


    with context.begin_transaction():
        context.run_migrations()
else:
    # В іншому випадку запускаємо онлайн міграції
    run_migrations_online()
