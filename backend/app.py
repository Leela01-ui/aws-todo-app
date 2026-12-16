
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import get_db_connection

app = Flask(__name__)
CORS(app)


# Test API
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "TaskFlow Flask API is running!",
        "status": "success"
    }), 200


# Get all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
        tasks = cursor.fetchall()

        return jsonify(tasks), 200

    except Exception as error:
        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# Create a new task
@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()
    description = data.get("description", "")

    if not title:
        return jsonify({"error": "Task title is required"}), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO tasks (title, description, status)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (title, description, "pending"))
        connection.commit()

        return jsonify({
            "message": "Task created successfully",
            "id": cursor.lastrowid
        }), 201

    except Exception as error:
        if connection:
            connection.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# Update a task
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json(silent=True) or {}

    allowed_fields = ["title", "description", "status"]
    updates = []
    values = []

    for field in allowed_fields:
        if field in data:
            value = data[field]

            if field == "title":
                if not isinstance(value, str) or not value.strip():
                    return jsonify({"error": "Task title cannot be empty"}), 400
                value = value.strip()

            if field == "status" and value not in ["pending", "completed"]:
                return jsonify({"error": "Invalid task status"}), 400

            updates.append(f"{field} = %s")
            values.append(value)

    if not updates:
        return jsonify({"error": "No valid fields provided"}), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        values.append(task_id)

        query = (
            "UPDATE tasks SET "
            + ", ".join(updates)
            + " WHERE id = %s"
        )

        cursor.execute(query, tuple(values))
        connection.commit()

        if cursor.rowcount == 0:
            cursor.execute("SELECT id FROM tasks WHERE id = %s", (task_id,))
            if cursor.fetchone() is None:
                return jsonify({"error": "Task not found"}), 404

        return jsonify({"message": "Task updated successfully"}), 200

    except Exception as error:
        if connection:
            connection.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


# Delete a task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
        connection.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Task not found"}), 404

        return jsonify({"message": "Task deleted successfully"}), 200

    except Exception as error:
        if connection:
            connection.rollback()
        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
