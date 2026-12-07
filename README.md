<!-- This is a feature update -->
# EE471 CI/CD Playground

The Django polls app from the official Django tutorial (parts 1-7), used to practice CI/CD
with GitHub Actions.

## Run locally

Needs Python 3.12 or later.

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser   # for the admin site
.venv/bin/python manage.py runserver          # http://127.0.0.1:8000/polls/
```

Run the tests with `.venv/bin/python manage.py test polls`.

## Pages

| URL | Page |
|---|---|
| `/polls/` | The five latest published questions |
| `/polls/<id>/` | A question with its choices and a vote form |
| `/polls/<id>/results/` | The votes for each choice |
| `/admin/` | The admin site, to add and edit questions and choices |
