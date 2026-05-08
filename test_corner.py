from sort_heroes import SortHeroes
from unittest.mock import patch, Mock

class TestCorner:
    def test_get_highest_where_no_required_gender(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Batwoman",
                "appearance": {
                    "gender": "Female", "height": ["123", "126 meters"]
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
            result = SortHeroes().get_the_highest("Male", True)

        assert result == {}

    def test_get_highest_where_no_required_has_job(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Batwoman",
                "appearance": {
                    "gender": "Female", "height": ["123", "126 meters"]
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
            result = SortHeroes().get_the_highest("Female", False)

        assert result == {}



    def test_get_highest_where_high_is_same(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "127 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Batwoman",
                "appearance": {
                    "gender": "Female", "height": ["123", "127 meters"]
                },
                "work": {"occupation": "Businessman", "base": "Gotham"},
            },
            {
                "id": 3,
                "name": "Superwomen",
                "appearance": {
                    "gender": "Female", "height": ["123", "127 meters"],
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
        assert 1 == result['id']

    def test_get_highest_with_single_hero(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "190 cm"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Male", True)
            assert result['id'] == 1

    def test_get_highest_with_hero_height_in_feet(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "6.2 feet"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            }
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Male", True)
            assert result == {}