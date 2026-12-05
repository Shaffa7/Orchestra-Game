from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Game state stored in memory
game_state = {}


def reset_game():
    global game_state
    game_state = {
        "musicians": ["Flute", "Violin", "Cello", "Trumpet", "Timpani"],
        "status_list": ["Waiting", "Waiting", "Waiting", "Waiting", "Waiting"],
        "harmony": 100,
        "index": 0,
        "target_beat": random.randint(1, 5),
        "message": "Press SPACEBAR or click HIT BEAT to cue the Flute!",
        "game_over": False,
        "rating": ""
    }


def check_beat(target_beat, player_input):
    cleaned = str(player_input).strip()
    if cleaned == str(target_beat):
        return True
    elif cleaned == "":
        guess = random.randint(1, 5)
        return guess == target_beat
    return False


def get_rating(harmony, status_list):
    out_of_tune = status_list.count("OUT OF TUNE")
    if harmony <= 0:
        return "BOOOED OFF STAGE (Total Discord)"
    elif harmony >= 80 and out_of_tune == 0:
        return "STANDING OVATION (Symphony Master)"
    elif harmony >= 50:
        return "WARM APPLAUSE (Chaotic Charm)"
    else:
        return "AWKWARD SILENCE (Needs Rehearsal)"


@app.route("/")
def home():
    reset_game()
    return render_template("index.html")


@app.route("/state", methods=["GET"])
def get_state():
    return jsonify(game_state)


@app.route("/play", methods=["POST"])
def play_turn():
    if game_state["game_over"]:
        return jsonify(game_state)

    data = request.get_json()
    player_input = data.get("beat", "")
    idx = game_state["index"]
    musician = game_state["musicians"][idx]
    target = game_state["target_beat"]

    hit = check_beat(target, player_input)

    if hit:
        game_state["status_list"][idx] = "IN TUNE"
        game_state["harmony"] = min(100, game_state["harmony"] + 5)
        game_state["message"] = f"Spot on! {musician} is IN TUNE and keeps playing!"
    else:
        game_state["status_list"][idx] = "OUT OF TUNE"
        game_state["harmony"] = max(0, game_state["harmony"] - 25)
        game_state["message"] = f"Missed beat {target}! {musician} is shrieking OUT OF TUNE!"

    game_state["index"] += 1

    if game_state["index"] >= len(game_state["musicians"]) or game_state["harmony"] <= 0:
        game_state["game_over"] = True
        game_state["rating"] = get_rating(game_state["harmony"], game_state["status_list"])
    else:
        game_state["target_beat"] = random.randint(1, 5)

    return jsonify(game_state)


@app.route("/reset", methods=["POST"])
def restart():
    reset_game()
    return jsonify(game_state)


if __name__ == "__main__":
    reset_game()

    app.run(host="127.0.0.1", port=9500, debug=False, use_reloader=False)