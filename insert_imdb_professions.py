import mysql.connector as mqc


def get_db_connection():
    return mqc.connect(
        host="127.0.0.1",
        user="root",
        password="password",
        database="imdb",
    )


def extract_unique_professions(cursor) -> list[tuple[str]]:
    cursor.execute("""
        SELECT DISTINCT primaryProfession
        FROM `name_basics`
        WHERE primaryProfession IS NOT NULL
          AND TRIM(primaryProfession) <> ''
        """)
    professions: set[str] = set()
    for (raw_prof,) in cursor.fetchall():
        for token in raw_prof.split(","):
            cleaned = token.strip()
            if cleaned:
                professions.add(cleaned)
    return [(name,) for name in sorted(professions)]


def insert_professions(conn, rows: list[tuple[str]]) -> int:
    if not rows:
        return 0
    query = "INSERT IGNORE INTO `professions` (prof_name) VALUES (%s)"
    cursor = conn.cursor()
    try:
        cursor.executemany(query, rows)
        conn.commit()
        return cursor.rowcount
    except mqc.Error:
        conn.rollback()
        raise
    finally:
        cursor.close()


def main() -> None:
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        rows = extract_unique_professions(cursor)
        affected = insert_professions(conn, rows)
        print(f"고유 직업 {len(rows)}건 추출, {affected}개 행 반영 완료.")
    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    main()
