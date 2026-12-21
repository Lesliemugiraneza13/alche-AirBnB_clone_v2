# web_flask

Flask web application scripts for the AirBnB clone v2 project. Each script
starts a development server on `0.0.0.0:5000`.

## Run

From the root of the repository:

    python3 -m web_flask.0-hello_route

Replace `0-hello_route` with the name of the script, without `.py`.

## Scripts

| Script | What it does |
| --- | --- |
| `0-hello_route.py` | Displays `Hello HBNB!` on `/` |
| `1-hbnb_route.py` to `6-number_odd_or_even.py` | Static and dynamic routes, then Jinja templates |
| `7-states_list.py` | Lists all `State` objects on `/states_list` |
| `8-cities_by_states.py` | Lists states with their cities on `/cities_by_states` |
| `9-states.py` | Shows `/states` and `/states/<id>` |
| `10-hbnb_filters.py` | Renders the filters page with states, cities and amenities |

## Notes

- Scripts 7 to 10 read data through `models.storage`, so they work with
  `FileStorage` or `DBStorage`, depending on `HBNB_TYPE_STORAGE`.
- `storage.close()` runs after each request to release the database session.
- Templates are in `templates/` and static files are in `static/`.
