from sort_heroes import SortHeroes
from unittest.mock import patch, Mock

class TestNegative:
    def test_get_highest_with_invalid_gender_meaning(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Batman",
                "appearance": {
                    "gender": "Male", "height": ["123", "126 meters"]
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            },
            {
                "id": 3,
                "name": "Superwomen",
                "appearance": {
                    "gender": "Female", "height": ["123", "126 meters"],
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Jin", True)

        assert result is None

    def test_get_highest_with_invalid_has_job(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Batman",
                "appearance": {
                    "gender": "Male", "height": ["123", "126 meters"]
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            },
            {
                "id": 3,
                "name": "Superwomen",
                "appearance": {
                    "gender": "Female", "height": ["123", "126 meters"],
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", "Not")

        assert result is None

    def test_get_highest_with_invalid_height_format(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "invalid_height"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Male", True)
            assert result == {}

    def test_get_highest_where_high_is_negative(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "-123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Batwoman",
                "appearance": {
                    "gender": "Female", "height": ["123", "-126 meters"]
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            },
            {
                "id": 3,
                "name": "Superwomen",
                "appearance": {
                    "gender": "Female", "height": ["123", "-127 meters"],
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", True)

        assert result is not None
        assert result == {}

    def test_get_highest_without_base_in_response(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "invalid_height"]},
                "work": {"occupation": "Reporter"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Male", True)
            assert result == {}

    def test_get_highest_without_high_in_response(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male"},
                "work": {"occupation": "Reporter","base": "Gotham"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Male", True)
            assert result == {}


    def test_get_highest_with_only_one_valid_hero_in_response(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "-123 meters"]},
                "work": {"occupation": "Reporter"},
            },
            {
                "id": 2,
                "name": "Batwoman",
                "appearance": {
                    "gender": "Female", "height": ["123", "-126 meters"]
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            },
            ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", True)

        assert result is not None
        assert result == {}

    def test_bad_request(self):
        mock_response = Mock()
        mock_response.status_code = 400
        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", True)

        assert result is not None
        assert result == {}

