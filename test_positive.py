from sort_heroes import SortHeroes
from unittest.mock import patch, Mock

class TestPositive:
    def test_get_highest_male_with_job(self):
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
                    "gender": "Male", "height": ["123", "127 meters"]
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

        assert result is not None
        assert 2 == result['id']

    def test_get_highest_male_with_not_job(self):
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
                    "gender": "Male", "height": ["123", "128 meters"]
                },
                "work": {"occupation": "Businessman", "base": "-"},
            },
            {
                "id": 3,
                "name": "Superwomen",
                "appearance": {
                    "gender": "Female", "height": ["123", "126 meters"],
                },
                "work": {"occupation": "Businessman", "base": "-"},
            }
        ]
        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Male", False)

        assert result is not None
        assert 2 == result['id']

    def test_get_highest_female_with_not_job(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Harly Quinn",
                "appearance": {
                    "gender": "Female", "height": ["123", "128 meters"]
                },
                "work": {"occupation": "Businessman", "base": "-"},
            },
            {
                "id": 3,
                "name": "Superwomen",
                "appearance": {
                    "gender": "Female", "height": ["123", "126 meters"],
                },
                "work": {"occupation": "Businessman", "base": "-"},
            }
        ]
        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", False)

        assert result is not None
        assert 2 == result['id']

    def test_get_highest_female_with_job(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Harly Quinn",
                "appearance": {
                    "gender": "Female", "height": ["123", "128 meters"]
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
            result = SortHeroes().get_the_highest("Female", True)

        assert result is not None
        assert 2 == result['id']

    def test_get_highest_female_with_job_different_units_of_measurement(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Harly Quinn",
                "appearance": {
                    "gender": "Female", "height": ["123", "126 cm"]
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
        assert 3 == result['id']

    def test_get_highest_female_with_job_with_high_is_decimal(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Superman",
                "appearance": {"gender": "Male", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": "Metropolis"},
            },
            {
                "id": 2,
                "name": "Harly Quinn",
                "appearance": {
                    "gender": "Female", "height": ["123", "126.5 meters"],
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
            result = SortHeroes().get_the_highest("Female", True)

        print(result)
        assert result is not None
        assert 2 == result['id']

    def test_get_highest_with_empty_heroes_list(self):
        mock_response = Mock()
        mock_response.json.return_value = []
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Male", True)
            assert result == {}

    def test_get_highest_where_high_with_spaces(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "123  meters  "]},
                "work": {"occupation": "Reporter", "base": "Gotham"},
            },
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", True)

        assert result is not None
        assert 1 == result['id']

    def test_get_highest_where_base_is_empty(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": " "},
            },
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", False)

        assert 1 == result["id"]

    def test_get_highest_where_base_is_empty2(self):
        test_heroes = [
            {
                "id": 1,
                "name": "Super Lady",
                "appearance": {"gender": "Female", "height": ["123", "123 meters"]},
                "work": {"occupation": "Reporter", "base": ""},
            },
        ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
            result = SortHeroes().get_the_highest("Female", False)

        assert 1 == result["id"]

    def test_get_highest_response_dict(self):
        test_heroes = [
             {
            "id": 1,
            "name": "Super Lady",
            "appearance": {"gender": "Female", "height": ["123", "123 meters"]},
            "work": {"occupation": "Reporter", "base": "Gotham"},
        },
    ]

        mock_response = Mock()
        mock_response.json.return_value = test_heroes
        mock_response.status_code = 200

        with patch("requests.Session.get", return_value=mock_response):
         result = SortHeroes().get_the_highest("Female", True)

        assert isinstance(result, dict)
        assert result != {}
        assert 'name' in result
        assert 'id' in result
        assert 'appearance' in result
        assert 'work' in result
        assert result['appearance']['gender'] == "Female"
        assert result['work']['base'] == "Gotham"

