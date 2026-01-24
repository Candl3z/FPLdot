"""Module to connect to PostgreSQL database running in Docker."""

import psycopg2

for_test = "postgres"


def connect_to_postgres() -> tuple[
    psycopg2.extensions.connection | None, psycopg2.extensions.cursor | None
]:
    """Connect to PostgreSQL database running in Docker."""
    connection = psycopg2.connect(
        host="localhost", database="postgres", user="postgres", password=for_test, port=5432
    )
    cursor = connection.cursor()
    return connection, cursor


def close_connection(
    connection: psycopg2.extensions.connection, cursor: psycopg2.extensions.cursor
) -> None:
    """Close database connection."""
    if cursor:
        cursor.close()
    if connection:
        connection.close()


if __name__ == "__main__":
    conn, cur = connect_to_postgres()
    if conn:
        close_connection(conn, cur)
