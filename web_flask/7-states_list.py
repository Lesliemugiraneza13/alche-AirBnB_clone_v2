#!/usr/bin/python3
"""Start a Flask web application that lists the State objects."""
from flask import Flask, render_template
from models import storage
from models.state import State

app = Flask(__name__)


@app.teardown_appcontext
def close_storage(exception):
    """Remove the current SQLAlchemy Session after each request."""
    storage.close()


@app.route("/states_list", strict_slashes=False)
def states_list():
    """Display an HTML page with the State objects sorted by name."""
    states = sorted(storage.all(State).values(), key=lambda s: s.name)
    return render_template("7-states_list.html", states=states)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
