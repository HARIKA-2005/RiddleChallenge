import random
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "your_secret_key"

# List of riddles (30 riddles)
riddles = [
    {"question": "I speak without a mouth and hear without ears. What am I?", "answer": "echo"},
    {"question": "The more of me you take, the more you leave behind. What am I?", "answer": "footsteps"},
    {"question": "What has keys but can’t open locks?", "answer": "piano"},
    {"question": "I’m tall when I’m young and short when I’m old. What am I?", "answer": "candle"},
    {"question": "What has to be broken before you can use it?", "answer": "egg"},
    {"question": "What has hands but can’t clap?", "answer": "clock"},
    {"question": "The more you take out of me, the bigger I get. What am I?", "answer": "hole"},
    {"question": "What belongs to you but is used more by others?", "answer": "name"},
    {"question": "What gets wetter the more it dries?", "answer": "towel"},
    {"question": "What has a neck but no head?", "answer": "bottle"},
    {"question": "What has one eye but cannot see?", "answer": "needle"},
    {"question": "What has many teeth but cannot bite?", "answer": "comb"},
    {"question": "The more you share me, the less I become. What am I?", "answer": "secret"},
    {"question": "What comes down but never goes up?", "answer": "rain"},
    {"question": "What has an endless supply of letters but starts empty?", "answer": "mailbox"},
    {"question": "What has cities, but no houses; forests, but no trees; and water, but no fish?", "answer": "map"},
    {"question": "What runs but never walks, has a bed but never sleeps?", "answer": "river"},
    {"question": "What has words but never speaks?", "answer": "book"},
    {"question": "I’m always in front of you but can’t be seen. What am I?", "answer": "future"},
    {"question": "I fly without wings and cry without eyes. What am I?", "answer": "cloud"},
    {"question": "What has roots that nobody sees and is taller than trees?", "answer": "mountain"},
    {"question": "I’m always hungry and must be fed, but if you give me water, I die. What am I?", "answer": "fire"},
    {"question": "What has an ear but cannot hear?", "answer": "corn"},
    {"question": "What invention lets you look right through a wall?", "answer": "window"},
    {"question": "What is full of holes but still holds water?", "answer": "sponge"},
    {"question": "What has four legs in the morning, two legs at noon, and three legs in the evening?", "answer": "man"},
    {"question": "I’m always moving but never get tired or hungry. What am I?", "answer": "time"},
    {"question": "The more you take away from me, the larger I get. What am I?", "answer": "hole"},
    {"question": "I have branches but no fruit, trunk, or leaves. What am I?", "answer": "bank"},
    {"question": "I’m light as a feather, yet the strongest person can’t hold me for long. What am I?", "answer": "breath"},
    {"question": "A girl who doesn't have boobs or butt?", "answer": "deepu"}
]

def get_random_riddle():
    return random.choice(riddles)

@app.route("/")
def home():
    if "score" not in session:
        session["score"] = 0
    riddle = get_random_riddle()
    session["answer"] = riddle["answer"]
    return render_template("game.html", score=session["score"], riddle=riddle["question"])

@app.route("/play", methods=["POST"])
def play():
    user_answer = request.form["answer"].strip().lower()
    correct_answer = session.get("answer").lower()

    if user_answer == correct_answer:
        result = f"✅ Correct! The answer was '{correct_answer}'."
        session["score"] += 1
    else:
        result = f"❌ Wrong! The correct answer was '{correct_answer}'."
        session["score"] -= 1

    # New riddle
    riddle = get_random_riddle()
    session["answer"] = riddle["answer"]

    return render_template("game.html", score=session["score"], riddle=riddle["question"], result=result)

@app.route("/reset")
def reset():
    session["score"] = 0
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)