# Orchestra – Rhythm Game

An interactive rhythm-based game developed using Python and Flask, where players must match beats to keep an orchestra playing in harmony.

## Live Demo

[Play Orchestra Game](https://orchestra-game.onrender.com/)

## Features

- Interactive beat-matching gameplay
- Five different musical instruments
- Flute, Violin, Cello, Trumpet, and Timpani
- Keyboard and button-based beat input
- Real-time harmony score tracking
- Musician status tracking (In Tune / Out of Tune)
- Performance ratings based on final harmony
- Restart game functionality

## Game Logic

- Players enter the correct beat to keep musicians in tune.
- Correct beats increase the harmony score.
- Incorrect beats decrease the harmony score.
- The game ends when all musicians have played or harmony reaches zero.
- Final performance ratings are generated based on the harmony score and musician statuses.

## Technologies Used

- **Python** – Game logic and beat matching
- **Flask** – Backend development
- **HTML** – Webpage structure
- **CSS** – User interface styling
- **JavaScript** – Interactive gameplay

## Project Structure

```text
Orchestra/
│
├── app.py
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

## How to Run Locally

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Orchestra-Game
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Flask application:

```bash
python app.py
```

5. Open your browser:

```text
http://127.0.0.1:9500/
```

## Author

**Shaffa Alure**

GitHub: [Shaffa7](https://github.com/Shaffa7)
