"""The database address is built from the same variables Docker Compose uses."""

from sqlalchemy.engine import make_url

from src.db import build_database_url


def test_database_url_wins_when_set():
    env = {"DATABASE_URL": "postgresql://a:b@host/db", "POSTGRES_PASSWORD": "ignored"}
    assert build_database_url(env) == make_url("postgresql://a:b@host/db")


def test_password_comes_from_postgres_variables():
    url = build_database_url({"POSTGRES_PASSWORD": "p@ss/word:1"})
    assert url.password == "p@ss/word:1"
    assert (url.username, url.host, url.port, url.database) == (
        "payslips", "localhost", 5432, "payslips"
    )


def test_container_can_point_at_the_db_service():
    url = build_database_url({"POSTGRES_HOST": "db", "POSTGRES_USER": "me", "POSTGRES_DB": "mine"})
    assert (url.host, url.username, url.database) == ("db", "me", "mine")
