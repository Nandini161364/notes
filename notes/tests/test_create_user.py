import pytest

from notes.tests.factories import UserFactory

@pytest.mark.django_db
class TestCreateUser:
    def test_create_user_success(self):
        user = UserFactory()
        assert user.username is not None
        assert user.email is not None
        assert user.password is not None

    