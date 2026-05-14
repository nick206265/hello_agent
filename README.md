# Questionnaire API

A simple questionnaire backend API built with FastAPI that provides endpoints for managing questions and storing user answers in memory.

## Features

- GET /questions - Returns a fixed list of questionnaire questions
- POST /answers - Saves user answers in memory storage
- GET /answers - Retrieves all saved answers (for debugging)

## API Endpoints

### Get Questions
```
GET /questions
```

Returns a list of 5 preset questionnaire questions.

### Save Answers
```
POST /answers
```

Saves user answers to memory storage. Accepts a list of answers.

### Get Saved Answers
```
GET /answers
```

Returns all currently saved answers (for debugging purposes).

## Requirements

- Python 3.7+
- FastAPI
- Uvicorn

## Installation

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python start_server.py
```

The server will start on port 8000 by default. You can access the API documentation at `http://localhost:8000/docs`.

## Usage

1. Get the questions: `GET /questions`
2. Submit answers: `POST /answers` with a list of answer objects
3. View saved answers: `GET /answers`

## Data Storage

Answers are stored in memory (RAM) and will be lost when the server restarts.