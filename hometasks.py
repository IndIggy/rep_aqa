from datetime import date

import requests
from pydantic import BaseModel, TypeAdapter, Field, field_validator
from typing import List, Optional
import urllib3
import certifi

# # Lesson 1 - Библиотека requests
# # Получить всех персонажей "Rick and Morty"
# # Описание:
# # Используй GET-запрос к Rick and Morty API
# # Выведи список имён всех персонажей с помощью response.json()
# # API Endpoint: https://rickandmortyapi.com/api/character
# #
# # Что нужно сделать:
# # Отправить GET-запрос к API
# # Извлечь имена персонажей из ответа
# # Вывести список всех имён

urllib3.disable_warnings()


def get_all_characters():
    response = requests.get(
        url=f'https://rickandmortyapi.com/api/characters',
        # verify=False  # Обход SSL сертификата
        verify=certifi.where()
    )
    character = response.json()


print(get_all_characters().results[0].name)
# ЖДУ ПОЧИНКИ ВПН
#########################################################################################################################################
# # Lesson 2 Pydantic - Часть 1
# # Создайте класс Item используя Pydantic BaseModel,
# # который будет представлять товар с полями name (строка) и price (целое число).
# # Далее, создайте экземпляр этого класса из данных JSON {"name": "Laptop", "price": 1500},
# # валидируйте данные и выведите объект класса в консоль.
# # Расширьте задание 1, добавив возможность валидации списка товаров.
# # Создайте класс ItemList с одним полем items, которое будет представлять список экземпляров класса Item.
# # Валидируйте следующий список товаров и выведите результат в консоль
# class ItemList(BaseModel):
#     name: str
#     price: int
#
#
# adapter = TypeAdapter(list[ItemList])
#
# response = [
#     {"name": "Laptop", "price": 1500},
#     {"name": "Smartphone", "price": 800},
# ]
#
# items = adapter.validate_python(response)  # validate_python т.к. это не json
# print(items)
#########################################################################################################################################
# # Lesson 3 Pydantic - Часть 2
# # Создайте Pydantic модель для поста в блоге. Модель должна называться BlogPost и содержать следующие поля:
# #
# # id: уникальный идентификатор поста (целое число, больше 0)
# # title: заголовок поста (строка от 5 до 100 символов)
# # content: содержимое поста (строка без ограничений по длине)
# # published: статус опубликования (логическое значение, по умолчанию True)
# # tags: список тегов (список строк, может быть пустым)
# class BlogPost(BaseModel):
#     id: int = Field(ge=1)
#     title: str = Field(min_length=5, max_length=100)
#     content: str
#     published: bool = Field(default=True)
#     tags: Optional[List[str]] = None
...
# # Создайте расширенную Pydantic модель для пользователя. Модель должна называться User и включать в себя следующие поля:
# #
# # username: имя пользователя (строка от 3 до 50 символов)
# # email: адрес электронной почты (строка от 5 до 100 символов)
# # is_active: статус активности пользователя (логическое значение, по умолчанию True)
# # roles: роли пользователя в системе (List из строк, может быть пустым списком)
# # age: возраст пользователя (Optional[int], может быть None, если возраст не указан, но если указан, то должен быть от 18 до 120 лет)
# class User(BaseModel):
#     username: str = Field(min_length=3, max_length=50)
#     email: str = Field(min_length=5, max_length=100)
#     is_active: bool = Field(default=True)
#     roles: List[str] = None
#     age: Optional[int] = Field(ge=18, le=120, default=None)
...
# # На основе предыдущих заданий, создайте вложенную модель Order, которая будет содержать customer_name (строка),
# # order_date (дата в формате YYYY-MM-DD) и items (список товаров из задания 2).
# # Используйте кастомный валидатор для order_date, чтобы проверить, что дата не из прошлого.
# # Валидируйте и выведите в консоль следующий заказ:
# class ItemList(BaseModel):
#     name: str
#     price: int
#
#
# adapter = TypeAdapter(list[ItemList])
#
#
# class Order(BaseModel):
#     customer_name: str
#     order_date: date
#     items: List[ItemList]
#
#     @field_validator("order_date")
#     def correct_date(cls, value):
#         if value < date.today():
#             raise ValueError("Дата не может быть в прошлом")
#         return value
#
#
# response = {
#   "customer_name": "Alex",
#   "order_date": "2026-12-31",
#   "items": [
#     {"name": "Laptop", "price": 1500},
#     {"name": "Smartphone", "price": 800}
#   ]
# }
#
# print(Order(**response))
#########################################################################################################################################
# # Lesson 4 Service Object Model


import json
import allure
import requests
from pydantic import BaseModel


class Helper:

    def attach_response(self, response):
        result = json.dumps(response, indent=4)
        allure.attach(
            body=result,
            name="API response",
            attachment_type=allure.attachment_type.JSON
        )

    def _validate_response(self, response: requests.Response, model: type[BaseModel], status_code: int = 200,
                           success: bool = True):
        self.attach_response(response.json())
        if success:
            assert response.status_code == status_code, response.json()
            if isinstance(response.json(), dict):
                return model(**response.json())
            elif isinstance(response.json(), list):
                return [model(**item) for item in response.json()]
        else:
            assert response.status_code != 200, response.json()


