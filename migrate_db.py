"""
Database migration script.
Adds columns introduced in v3 that may be missing from older databases:
  - modules.attack_technique
  - modules.attack_tactic
  - modules.nist_function
  - modules.nice_work_role

Safe to run multiple times -- skips columns that already exist.

Usage:
    python migrate_db.py
"""

import sqlite3
import os
import sys

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "instance", "nhs_cybersec.db")

MIGRATIONS = [
    ("modules", "attack_technique", "TEXT DEFAULT NULL"),
    ("modules", "attack_tactic",    "TEXT DEFAULT NULL"),
    ("modules", "nist_function",    "TEXT DEFAULT NULL"),
    ("modules", "nice_work_role",   "TEXT DEFAULT NULL"),
]


def get_existing_columns(cursor, table):
    cursor.execute(f"PRAGMA table_info({table})")
    return {row[1] for row in cursor.fetchall()}


def run():
    if not os.path.exists(DB_PATH):
        print(f"ERROR: database not found at {DB_PATH}")
        sys.exit(1)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    changed = 0

    for table, column, col_def in MIGRATIONS:
        existing = get_existing_columns(cur, table)
        if column in existing:
            print(f"  [skip]  {table}.{column} already exists")
        else:
            cur.execute(f"ALTER TABLE {table} ADD COLUMN {column} {col_def}")
            print(f"  [added] {table}.{column}")
            changed += 1

    conn.commit()
    conn.close()

    if changed:
        print(f"\nMigration complete -- {changed} column(s) added.")
    else:
        print("\nDatabase is already up to date.")


if __name__ == "__main__":
    print(f"Migrating: {DB_PATH}\n")
    run()
