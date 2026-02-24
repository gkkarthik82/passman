from password_manager.generator import getting_equal_length, generate_secure_password
import string

def test_getting_equal_length_sums_to_num():
    assert sum(getting_equal_length(10)) == 10
    assert sum(getting_equal_length(11)) == 11
    assert sum(getting_equal_length(12)) == 12

def test_getting_equal_length_nearly_equal():
    parts = getting_equal_length(11)
    assert max(parts) - min(parts) <= 1

def test_generate_password_length_and_categories():
    pwd = generate_secure_password(12)
    assert len(pwd) == 12
    assert any(c in string.ascii_lowercase for c in pwd)
    assert any(c in string.ascii_uppercase for c in pwd)
    assert any(c in string.digits for c in pwd)
    assert any(c in string.punctuation for c in pwd)