from http import HTTPStatus
from types import SimpleNamespace

import pytest
from django.contrib.auth.models import Permission
from django.template import RequestContext, Template
from django.urls import NoReverseMatch, reverse, reverse_lazy


def get_section_url(object_id, index):
    return reverse("admin:example_sectionuser_list_section", args=(object_id, index))


@pytest.mark.django_db
def test_sections_template(admin_client):
    response = admin_client.get(reverse_lazy("admin:example_sectionuser_changelist"))
    assert response.status_code == HTTPStatus.OK
    assert "Section template successfully rendered" in response.content.decode()


@pytest.mark.django_db
def test_sections_related_table(admin_client):
    response = admin_client.get(reverse_lazy("admin:example_sectionuser_changelist"))
    assert response.status_code == HTTPStatus.OK
    assert "Related log entries" in response.content.decode()
    assert "No data" in response.content.decode()


@pytest.mark.django_db
def test_sections_lazy_not_rendered_in_changelist(admin_client, admin_user):
    response = admin_client.get(reverse_lazy("admin:example_sectionuser_changelist"))
    content = response.content.decode()

    assert response.status_code == HTTPStatus.OK
    assert "Lazy tags" not in content
    assert f'hx-get="{get_section_url(admin_user.pk, 2)}"' in content
    assert f'hx-get="{get_section_url(admin_user.pk, 3)}"' in content

    # Only lazy sections are loaded later
    assert f'hx-get="{get_section_url(admin_user.pk, 0)}"' not in content
    assert f'hx-get="{get_section_url(admin_user.pk, 1)}"' not in content


@pytest.mark.django_db
@pytest.mark.parametrize("index", [2, 3])
def test_sections_lazy_view(admin_client, user_factory, tag_factory, index):
    user = user_factory(username="first@example.com")
    user.tags.add(tag_factory(name="first user tag"))
    another_user = user_factory(username="second@example.com")
    another_user.tags.add(tag_factory(name="second user tag"))

    response = admin_client.get(get_section_url(user.pk, index))
    content = response.content.decode()

    assert response.status_code == HTTPStatus.OK
    assert "Lazy tags" in content
    assert "first user tag" in content
    assert "second user tag" not in content
    assert "<html" not in content


@pytest.mark.django_db
def test_sections_lazy_view_not_found(admin_client, admin_user):
    for url in [
        get_section_url(admin_user.pk, 0),  # Section is not lazy
        get_section_url(admin_user.pk, 99),
        get_section_url(0, 2),
        get_section_url("invalid", 2),
    ]:
        assert admin_client.get(url).status_code == HTTPStatus.NOT_FOUND


def test_sections_lazy_url_requires_list_sections():
    with pytest.raises(NoReverseMatch):
        reverse("admin:example_user_list_section", args=(1, 0))


@pytest.mark.django_db
def test_sections_lazy_view_permissions(client, user_factory):
    user = user_factory(username="staff@example.com", is_staff=True)
    url = get_section_url(user.pk, 2)

    response = client.get(url)
    assert response.status_code == HTTPStatus.FOUND
    assert reverse("admin:login") in response.url

    client.force_login(user)
    assert client.get(url).status_code == HTTPStatus.FORBIDDEN

    user.user_permissions.add(
        *Permission.objects.filter(codename="view_sectionuser"),
    )
    assert client.get(url).status_code == HTTPStatus.OK


@pytest.mark.django_db
def test_sections_lazy_rendered_in_dataset(rf, user_factory, tag_factory):
    user = user_factory(username="sample@example.com")
    user.tags.add(tag_factory(name="sample tag title"))

    response = Template(
        "{% load unfold %}{% render_section section_class instance 0 %}"
    ).render(
        RequestContext(
            rf.get("/"),
            {
                "section_class": "example.admin.LazyTagSection",
                "instance": user,
                "cl": SimpleNamespace(is_dataset=True),
            },
        )
    )
    assert "sample tag title" in response
    assert "hx-get" not in response
