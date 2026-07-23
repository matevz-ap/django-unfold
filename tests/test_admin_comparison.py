import os
from http import HTTPStatus

import pytest

if os.environ.get("DJANGO_SETTINGS_MODULE") != "example.settings_comparison":
    pytest.skip(
        "Admin comparison tests require example.settings_comparison",
        allow_module_level=True,
    )


@pytest.mark.django_db
@pytest.mark.parametrize(
    ("url", "asset"),
    [
        ("/unfold-admin/example/user/", "unfold/css/styles.css"),
        ("/django-admin/example/user/", "admin/css/base.css"),
        (
            "/grappelli-admin/example/user/",
            "grappelli/stylesheets/screen.css",
        ),
    ],
)
def test_comparison_changelists_use_separate_themes(
    admin_client,
    url,
    asset,
):
    response = admin_client.get(url)

    assert response.status_code == HTTPStatus.OK
    assert asset.encode() in response.content


@pytest.mark.parametrize(
    ("url", "asset"),
    [
        ("/unfold-admin/login/", "unfold/css/styles.css"),
        ("/django-admin/login/", "admin/css/login.css"),
        (
            "/grappelli-admin/login/",
            "grappelli/stylesheets/screen.css",
        ),
    ],
)
def test_comparison_login_pages_use_separate_themes(client, url, asset):
    response = client.get(url)

    assert response.status_code == HTTPStatus.OK
    assert asset.encode() in response.content
