#!/usr/bin/python3
"""Start a Flask web application with the /states and /states/<id> routes."""
from flask import Flask, render_template
from models import storage
from models.state import State

app = Flask(__name__)


@app.teardown_appcontext
def close_storage(exception):
    """Remove the current SQLAlchemy Session after each request."""
    storage.close()


@app.route("/states", strict_slashes=False)
def states():
    """Display an HTML page with all the State objects sorted by name."""
    all_states = sorted(storage.all(State).values(), key=lambda s: s.name)
    return render_template("9-states.html", states=all_states)


@app.route("/states/<id>", strict_slashes=False)
def states_id(id):
    """Display the State with this id and its cities, or Not found!."""
    state = storage.all(State).get("State.{}".format(id))
    return render_template("9-states.html", state=state,
                           found=state is not None)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
