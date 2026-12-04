# Tic-Tac-Toe Server (INFO1112)

A multi-room, multi-client tic-tac-toe game over TCP, implementing the course's text-based protocol.

## What I built

- **Server (`server.py`):** a single-threaded, non-blocking server using `selectors`. It handles `REGISTER`/`LOGIN` with **bcrypt**-hashed passwords persisted to a JSON user database, and room creation, listing and joining as a player or viewer (up to 256 rooms). It also runs turn-based play with move validation, board broadcasts to players and viewers, win/draw detection, and forfeits on quit or disconnect. Malformed config and database files are rejected with clear errors.
- **Client (`client.py`):** an interactive command-line client that sends protocol messages, renders the board and handles messages arriving in a single TCP packet.
- **Game logic (`game.py`, `tictactoe.py`):** board representation and win/draw checks.

## Tech

Python 3 · `socket` · `selectors` · `bcrypt` · JSON

## Running

```bash
pip install bcrypt
cp ticTacToeUsers.example.json ticTacToeUsers.json
python server.py server_config.json
python client.py localhost 6502     # in another terminal, once per player
```

## Results

Black-box tests drove the real server with up to four TCP clients. They covered every protocol message and error status, all eight winning lines, draws, forfeits and malformed configuration files, and all tests passed. See [`TestReport.md`](TestReport.md) for details and screenshots.
