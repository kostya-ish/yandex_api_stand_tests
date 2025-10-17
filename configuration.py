# URL_SERVICE хранит базовый URL веб-сервиса, который используется для доступа к API или другим ресурсам.
# Значение должно быть скопировано из настроек или документации сервиса, к которому предоставляется доступ.
# Пример значения: "https://api.example.com"
URL_SERVICE = "https://bde86750-2894-486f-93ee-da5022c9a07c.serverhub.praktikum-services.ru"

# DOC_PATH содержит путь к документации веб-сервиса.
# Этот путь используется для формирования полного URL пути к документации, добавляя его к базовому URL сервиса.
# В результате получится что-то вроде "https://api.example.com/docs/"
DOC_PATH = "/docs/"

#Переменная, содержащая путь до логов
LOG_MAIN_PATH = "/api/logs/main/"

#Переменная, содержащая путь до таблицы
USERS_TABLE_PATH = "/api/db/resources/user_model.csv"

# CREATE_USER_PATH хранит путь к API-методу для создания нового пользователя.
# когда необходимо выполнить запрос на создание пользователя.
CREATE_USER_PATH = "/api/v1/users/"

#PRODUCTS_KITS_PATH хранит путь к API-методу для поиска наборов по продуктам
PRODUCTS_KITS_PATH = "/api/v1/products/kits/"