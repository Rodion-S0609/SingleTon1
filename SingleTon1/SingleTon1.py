# -*- coding: utf-8 -*-
class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("--- Создаем единое подключение к базе данных ---")
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
            cls._instance.query_count = 0 
        return cls._instance

    def execute_query(self, sql):
        self.query_count += 1
        print(f"Выполняю запрос: '{sql}'")
        print(f"Всего запросов через это соединение: {self.query_count}")

db_user = DatabaseConnection()
db_user.execute_query("SELECT * FROM users")

print("-" * 30)

db_admin = DatabaseConnection()
db_admin.execute_query("UPDATE settings SET theme='dark'")

print("-" * 30)

print(f"Итоговый счетчик в db_user: {db_user.query_count}")
print(f"Итоговый счетчик в db_admin: {db_admin.query_count}")
print(f"Это действительно один объект? {db_user is db_admin}")
