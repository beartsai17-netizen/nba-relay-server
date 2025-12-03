from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

NBA_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                  " AppleWebKit/537.36 (KHTML, like Gecko)"
                  " Chrome/121.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Origin": "https://www.nba.com",
    "Referer": "https://www.nba.com/",
}

NBA_BASE = "https://stats.nba.com/stats/"


@app.route("/")
def home():
    return "NBA Relay Server Running"


# Player Search
@app.route("/search")
def search():
    name = request.args.get("name")
    url = f"{NBA_BASE}playersearch?LeagueID=00&Season=2024-25&IsOnlyCurrentSeason=1&PlayerName={name}"
    res = requests.get(url, headers=NBA_HEADERS)
    return jsonify(res.json())


# Player Game Log (Latest Game)
@app.route("/latest")
def latest_game():
    player_id = request.args.get("player_id")
    url = f"{NBA_BASE}playergamelog?PlayerID={player_id}&Season=2024-25&SeasonType=Regular%20Season"
    res = requests.get(url, headers=NBA_HEADERS)
    return jsonify(res.json())


# Today Scoreboard
@app.route("/today")
def today_games():
    date = request.args.get("date")
    url = f"{NBA_BASE}scoreboardv3?LeagueID=00&GameDate={date}"
    res = requests.get(url, headers=NBA_HEADERS)
    return jsonify(res.json())


# Boxscore
@app.route("/box")
def boxscore():
    game_id = request.args.get("game_id")
    url = f"{NBA_BASE}boxscoretraditionalv3?GameID={game_id}&LeagueID=00"
    res = requests.get(url, headers=NBA_HEADERS)
    return jsonify(res.json())


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
