# ChronoLog API

## Description
A simple in-memory CRUD API for managing to-do items using Flask.

## Prerequisites
- Python 3.x
- Flask

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `python app.py`
3. The app will run on http://127.0.0.1:5000/

## API Endpoints
- `GET /` - Returns a success message
- `GET /api/v1/items` - Retrieves all to-do items
- `POST /api/v1/items` - Creates a new to-do item (requires JSON with `title`)
- `GET /api/v1/items/<int:item_id>` - Retrieves a specific to-do item by ID
- `PUT /api/v1/items/<int:item_id>` - Updates a to-do item (optional `title` or `completed` in JSON)
- `DELETE /api/v1/items/<int:item_id>` - Deletes a to-do item by ID