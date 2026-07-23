# Admin rendering comparison

This development-only setup exposes the same neutral `User` changelist through
Unfold, Django admin, and Grappelli. All three sites use the same database,
columns, ordering, search fields, related-object loading, and 100-row page size.
The comparison group uses Django 6.0 and Grappelli 5.0.

Install the optional comparison dependency:

```bash
uv sync --group dev --group comparison
```

Start the comparison server:

```bash
uv run --group comparison tests/server/manage.py runserver \
    --settings=example.settings_comparison
```

Verify all three template engines:

```bash
uv run --group comparison pytest -o addopts="" \
    --ds=example.settings_comparison --reuse-db --no-migrations \
    tests/test_admin_comparison.py
```

The admin sites are available at:

- Unfold: <http://127.0.0.1:8000/unfold-admin/>
- Django: <http://127.0.0.1:8000/django-admin/>
- Grappelli: <http://127.0.0.1:8000/grappelli-admin/>

All three sites use the existing example-project superuser and session database.
The `/grappelli/` URL is reserved for Grappelli's related lookup views.
