# GitHub Codespaces ♥️ Django

Welcome to your shiny new Codespace running Django! We've got everything fired up and running for you to explore Django.

You've got a blank canvas to work on from a git perspective as well. There's a single initial commit with what you're seeing right now - where you go from here is up to you!

Everything you do here is contained within this one codespace. There is no repository on GitHub yet. If and when you’re ready you can click "Publish Branch" and we’ll create your repository and push up your project. If you were just exploring then and have no further need for this code then you can simply delete your codespace and it's gone forever.

## installing dependancies

> ⚠️ **Environment variables**
>
> The project relies on several secrets/connection settings being set via
> environment variables.  In development you can keep them in a `.env` file
> at the repository root; `python-decouple` will load it automatically.
> When deploying (for example to Railway) make sure to configure the following
> variables in the service dashboard:
>
> * `SECRET_KEY` – a long random string (the default in settings should only
>   be used for testing).
> * `DEBUG` – `True` or `False`.
> * `ALLOWED_HOSTS` – comma‑separated hostnames.
> * `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`.
>
> Without `SECRET_KEY` Django will refuse to start, which is what you saw in
> your Railway build logs.

## installing dependancies

```python
pip install -r requirements.txt
```

### API documentation

After installing requirements, you can access automatically generated OpenAPI schema and interactive Swagger/Redoc UI once the server is running:

```bash
python manage.py runserver
# then open in browser:
# http://localhost:8000/api/schema/swagger-ui/
# or http://localhost:8000/api/schema/redoc/
```

## To collect static files:

```python
python manage.py collectstatic
```

## To run this application:

```python
python manage.py runserver
```
