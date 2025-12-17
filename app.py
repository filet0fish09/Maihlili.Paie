# Updated app.py for establishment-based separation system
# Necessary backend changes and query filters implemented here.

# Imports and configurations skipped for brevity
from flask import Flask, request

app = Flask(__name__)

@app.route("/filter-data", methods=["GET"])
def filter_data():
    establishment_id = request.args.get("establishment_id")
    # Sample query for filtering data by establishment_id
    # Assuming a database connection and models are set up
    data = query_data_by_establishment(establishment_id)
    return {"data": data}

def query_data_by_establishment(establishment_id):
    # Simulated data filtration logic based on establishment
    # Replace with actual database query logic
    return [
        {"id": 1, "name": "Employee A", "establishment_id": establishment_id},
        {"id": 2, "name": "Employee B", "establishment_id": establishment_id},
    ]

if __name__ == "__main__":
    app.run(debug=True)