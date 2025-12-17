from flask import Flask, jsonify, request

class TodoItem:
    """Represents a to-do item."""
    def __init__(self, id: int, title: str, completed: bool = False):
        """Initialize a TodoItem with id, title, and completed status."""
        self.id = id
        self.title = title
        self.completed = completed

app = Flask(__name__)

CHRONOLOG_DB = {}

@app.route('/')
def home():
    """Return a success message for the API."""
    return "ChronoLog API is running successfully!"

@app.route('/api/v1/items', methods=['GET'])
def get_items():
    """Retrieve all to-do items."""
    items = [item.__dict__ for item in CHRONOLOG_DB.values()]
    return jsonify(items)

@app.route('/api/v1/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    """Retrieve a specific to-do item by ID."""
    if item_id not in CHRONOLOG_DB:
        return jsonify({'error': 'Item not found'}), 404
    return jsonify(CHRONOLOG_DB[item_id].__dict__)

@app.route('/api/v1/items', methods=['POST'])
def create_item():
    """Create a new to-do item."""
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    new_id = max(CHRONOLOG_DB.keys()) + 1 if CHRONOLOG_DB else 1
    item = TodoItem(id=new_id, title=data['title'], completed=False)
    CHRONOLOG_DB[new_id] = item
    return jsonify(item.__dict__), 201

@app.route('/api/v1/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    """Update a to-do item by ID."""
    if item_id not in CHRONOLOG_DB:
        return jsonify({'error': 'Item not found'}), 404
    data = request.get_json()
    item = CHRONOLOG_DB[item_id]
    if 'title' in data:
        item.title = data['title']
    if 'completed' in data:
        item.completed = data['completed']
    return jsonify(item.__dict__)

@app.route('/api/v1/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    """Delete a to-do item by ID."""
    if item_id not in CHRONOLOG_DB:
        return jsonify({'error': 'Item not found'}), 404
    del CHRONOLOG_DB[item_id]
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)