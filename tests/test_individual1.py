from importlib import import_module

import pytest

pair_module = import_module("tasks.1.individual1")
Pair = pair_module.Pair
make_pair = pair_module.make_pair


def test_distance():
    assert Pair(3, 4).distance() == 5


def test_make_pair():
    pair = make_pair(3, 4)
    assert isinstance(pair, Pair)
    assert (pair.first, pair.second) == (3.0, 4.0)


@pytest.mark.parametrize(
    ("first", "second"),
    [("abc", 5), (3, None), ([], 4)],
)
def test_invalid_pair(first, second):
    with pytest.raises(TypeError, match="Параметры должны быть числами"):
        Pair(first, second)


def test_invalid_make_pair():
    with pytest.raises(TypeError, match="Параметры должны быть числами"):
        make_pair("abc", 5)


def test_read_retries_after_invalid_input(monkeypatch, capsys):
    answers = iter(["не число", "3", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    pair = Pair(0, 0)

    pair.read()

    assert (pair.first, pair.second) == (3.0, 4.0)
    assert "Ошибка" in capsys.readouterr().out


def test_display(capsys):
    Pair(3, 4).display()
    assert "first = 3.0, second = 4.0" in capsys.readouterr().out
