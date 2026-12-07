"""Приклад поганого тесту: get_angles викликається, але результат не перевіряється.

Назва не починається з test_, тому pytest не запускає файл разом з рештою тестів.
"""
from app import Figure


def test_get_angles_without_assert():
    for figure_type in Figure.FIGURES:
        Figure(figure_type, 1).get_angles
