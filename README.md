# Team Availability Tracker

A Flask and SQLite dashboard showing who on the team is available.

## Screenshots
| Desktop | Phone |
| --- | --- |
| ![Desktop view](screenshots/desktop.png) | <img src="screenshots/phone.png" alt="Phone view" width="250"> |

## Setup
Requires Python 3.9 or newer.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
python app.py
```
Open http://127.0.0.1:5000. `team.db` is created with six sample members on the first run. Delete it to reset.

## API
| Method | Path | Body | Result |
| --- | --- | --- | --- |
| GET | `/members` | none | All members |
| PATCH | `/members/<id>` | `{"available": true}` | Updated member (400 for bad input, 404 for unknown id) |

## Behaviour
A card changes colour and the count updates only after the server confirms. If the request fails or takes over 5 seconds, the toggle switches back and an error appears.

To try a failure: load the page, stop the server with Ctrl+C, then click a toggle.
