from users import find_user, get_user_name


def test_find_user_exists():
    assert find_user(1) == "alice"


def test_get_user_name():
    assert get_user_name(2) == "bob"