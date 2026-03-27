from pydantic import BaseModel, TypeAdapter
from typing import Optional
import json


class UserResponseModel(BaseModel):
    id: str
    name: str
    age: int
    # Сделаем поле is_student опциональным
    is_student: Optional[bool] = None  # если поля нет, то оно None
    # Современный подход: bool | None = False


response = {
    "id": "e123-345-bdsa3-3467",
    "name": "Nadya",
    "age": 28,
    "is_student": True  # или без поля, все отработает хорошо
}

# Валидация происходит в момент создания объекта класса UserResponseModel
# Создаем объект user и распаковываем словарь response
userr = UserResponseModel(**response.json())  # json() т.к. это ответ от сервера

# Еще способ валидации
# user = UserResponseModel.model_validate(response)
##########################################################################################################################################
# Пример со вложенностями - описываем их все в виде классов начиная с самой глубокой модели до главной

class PostModel(BaseModel):
    id: int
    content: str


class MainModel(BaseModel):
    id: int
    status: str
    tags: list[str]  # лист строк или List[str] , но тут будет from typing import List
    posts: dict[str, PostModel]  # словарь с ключами-строками и значениями из модели PostModel


response = {
    "id": 123,
    "status": "active",
    "tags": ["music", "people", "greeting"],
    "posts": {
        "post_1": {
            "id": 56,
            "content": "I'm sick"
        },
        "post_2": {
            "id": 46,
            "content": "I'm good"
        }
    }
}

model = MainModel(**response)
print(model.posts["post_1"].content)  # обращаемся по ключу к первому посту
print(model.tags[0])  # так работаем со списками
#########################################################################################################################################
# В ответе от сервера может вернуться список словарей.
# Поможет TypeAdapter - создает модель для валидации списка


class UserModel(BaseModel):
    id: int
    name: str | None = False
    content: str


adapter = TypeAdapter(list[UserModel])

response = [
    {
        "name": "Alex",
        "id": 56,
        "content": "I'm sick"
    },
    {
        "id": 46,
        "content": "I'm good"
    }
]

users = adapter.validate_python(response)  # validate_python т.к. это не json
print(users[0].id)
