import pytest

from app import Figure, main


def test_triangle_angles():
    assert Figure("трикутник", 1).get_angles == 3


@pytest.mark.parametrize("figure_type", ["квадрат", "прямокутник"])
def test_quadrangle_angles(figure_type):
    assert Figure(figure_type, 1).get_angles == 4


def test_unknown_type_uses_fallback():
    figure = Figure("квадрат", 1)
    figure.type = "коло"  # конструктор не пропустить "коло", тому змінюємо тип після створення
    assert figure.get_angles == 0


@pytest.mark.parametrize("length", [0, -1])
def test_invalid_length(length):
    with pytest.raises(AssertionError, match="Довжина має бути більшою за 0!"):
        Figure("квадрат", length)


def test_invalid_type():
    with pytest.raises(AssertionError, match="Невідомий тип фігури"):
        Figure("коло", 1)


def test_main_output(capsys):
    main()
    assert capsys.readouterr().out.splitlines() == [
        "квадрат: кутів = 4",
        "прямокутник: кутів = 4",
        "трикутник: кутів = 3",
    ]
