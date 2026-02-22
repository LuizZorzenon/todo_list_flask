

# To-Do List Flask

Simple to-do list application built with Flask and Google Firestore.

Summary: Minimal REST API to create, list, update, and delete tasks. Uses Firestore as the datastore and includes configuration for local and Docker usage.

Project structure
- `app/`: application code (routes, services, models)
- `run.py`: local entrypoint
- `requirements.txt`: Python dependencies
- `Dockerfile`: Docker image build instructions
- `serviceAccount.json`: Firestore credentials (do not commit to public repos)

Technologies: Python, Flask, Google Firestore

Prerequisites
- Python 3.10+ (virtualenv recommended)
- Google Cloud Firestore account and `serviceAccount.json`
- Docker (optional)

Local installation

1. Clone the repository:

	git clone <repo-url>
	cd todo_list_flask

2. (Optional) Create and activate a virtual environment:

	python -m venv .venv
	source .venv/bin/activate

3. Install dependencies:

	pip install -r requirements.txt

4. Add your Firestore credentials:

	- Place `serviceAccount.json` in the project root (or update the path in your environment).

Running the app locally

Run directly:

```
python run.py
```

The app will be available at http://127.0.0.1:5000 by default.

Running with Docker

1. Build the image:

```
docker build -t todo-list-flask .
```

2. Run the container (map port 5000):

```
docker run -p 5000:5000 -v $(pwd)/serviceAccount.json:/app/serviceAccount.json todo-list-flask
```

API Endpoints

The blueprint is registered under `/tasks`. Available endpoints:

- GET /tasks/ — list all tasks
- GET /tasks/<task_id> — get a task by id
- POST /tasks/ — create a task (JSON body)
- PUT /tasks/<task_id> — update a task (JSON body)
- DELETE /tasks/<task_id> — delete a task

Firestore configuration

- Ensure `serviceAccount.json` contains the correct credentials for your Google Cloud project.
- The Firestore client initialization can be found at `app/services/firestore_client.py` — adjust as needed.

Suggested next steps

- Add automated tests
- Improve validation and error responses
- Add authentication and production hardening



