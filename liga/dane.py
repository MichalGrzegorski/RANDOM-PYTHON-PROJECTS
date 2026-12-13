import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()
klucz = os.environ["FOOTBALL_API_KEY"]

url = "https://api.football-data.org/v4/competitions/PD/matches"
naglowki = {"X-Auth-Token": klucz}

odpowiedz = requests.get(url, headers=naglowki)

dane = odpowiedz.json()

print(dane.keys())

mecze = dane["matches"]

print(len(mecze))
