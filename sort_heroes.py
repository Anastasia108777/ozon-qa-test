import requests
from typing import Optional

class SortHeroes:
    ALL_HEROES_DATA_PATH = "all.json"
    BASE_URL = "https://akabab.github.io/superhero-api/api"

    def get_the_highest (self, gender: str, has_job: bool) -> Optional[dict]:
        api_response = requests.Session().get(f"{self.BASE_URL}/{self.ALL_HEROES_DATA_PATH}")

        if api_response.status_code != 200:
            return {}

        heroes = api_response.json()

        valid_genders = ["Male", "Female"]

        if gender not in valid_genders:
            return None

        if not isinstance(has_job, bool):
            return None

        highest_hero = {}
        highest_hero_height = 0

        for hero in heroes:
            if 'work' not in hero or 'base' not in hero["work"]:
                continue

            work_base = hero['work']['base']
            have_work_base = work_base not in ["-", " ", ""]

            if 'appearance' not in hero or 'height' not in hero['appearance'] or len(hero['appearance']['height']) < 2:
                continue
            
            hero_height_str = hero['appearance']['height'][1]

            if "meters" in hero_height_str:
                hero_height = float(hero_height_str.replace('meters', '').strip()) * 100
                hero_height = int(hero_height)
            elif "cm" in hero_height_str:
                hero_height = int(hero_height_str.replace('cm', '').strip())
            else:
                continue
            if hero['appearance']['gender'] != gender or have_work_base != has_job:
                continue

            if hero_height > highest_hero_height:
                highest_hero_height = hero_height
                highest_hero = hero

        return highest_hero

if __name__ == "__main__":
    sort_heroes_service = SortHeroes()
    result = sort_heroes_service.get_the_highest(gender="Female", has_job=False)
    print(result)