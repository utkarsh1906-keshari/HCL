"""
Oracle SQL Execution & Verification Runner (Project 10)
-------------------------------------------------------
Connects to an Oracle Database (local Oracle 21c XE / 23ai Free or Oracle Cloud)
using python-oracledb (thin mode - no Instant Client needed), executes:
  1. 01_create_tables.sql
  2. 02_load_data.sql
  3. 04_create_views.sql
  4. 03_analysis_queries.sql
and saves genuine query outputs to oracle_sql/oracle_verification_output.txt.

Usage:
  Set environment variables before running (never commit credentials!):
    ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN (e.g., localhost:1521/FREEPDB1)
  Then run:
    python oracle_sql/run_oracle_scripts.py
"""

from pathlib import Path
import os
import sys
import oracledb

SQL_DIR = Path(__file__).resolve().parent
OUT_FILE = SQL_DIR / "oracle_verification_output.txt"


def split_oracle_statements(sql_text: str) -> list[str]:
    """Split Oracle SQL/PLSQL script into executable statements."""
    statements = []
    buffer = []
    in_plsql = False

    for raw_line in sql_text.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("--"):
            continue
        upper = stripped.upper()
        if upper.startswith("SET DEFINE"):
            continue

        if upper.startswith("BEGIN") or upper.startswith("DECLARE"):
            in_plsql = True

        if in_plsql:
            if stripped == "/":
                stmt = "\n".join(buffer).strip()
                if stmt:
                    statements.append(stmt)
                buffer = []
                in_plsql = False
            else:
                buffer.append(raw_line)
        else:
            buffer.append(raw_line)
            if stripped.endswith(";"):
                stmt = "\n".join(buffer).strip()[:-1].strip()
                if stmt:
                    statements.append(stmt)
                buffer = []

    if buffer:
        stmt = "\n".join(buffer).strip().rstrip(";")
        if stmt:
            statements.append(stmt)
    return statements


def main() -> None:
    user = os.environ.get("ORACLE_USER")
    password = os.environ.get("ORACLE_PASSWORD")
    dsn = os.environ.get("ORACLE_DSN", "localhost:1521/FREEPDB1")

    if not user or not password:
        print(
            "Oracle credentials not set. Please set ORACLE_USER, ORACLE_PASSWORD, "
            "and ORACLE_DSN (e.g. localhost:1521/FREEPDB1 or localhost:1521/XEPDB1)."
        )
        sys.exit(1)

    output_lines = [f"Connected to Oracle DSN: {dsn}", ""]

    with oracledb.connect(user=user, password=password, dsn=dsn) as conn:
        with conn.cursor() as cur:
            for fname in ["01_create_tables.sql", "02_load_data.sql", "04_create_views.sql"]:
                sql_path = SQL_DIR / fname
                stmts = split_oracle_statements(sql_path.read_text(encoding="utf-8"))
                for s in stmts:
                    if s.upper() == "COMMIT":
                        conn.commit()
                    else:
                        cur.execute(s)
                conn.commit()
                msg = f"Executed {fname} ({len(stmts)} statements)"
                print(msg)
                output_lines.append(msg)

            output_lines.append("\n=== ANALYSIS QUERY RESULTS (03_analysis_queries.sql) ===")
            query_stmts = split_oracle_statements((SQL_DIR / "03_analysis_queries.sql").read_text(encoding="utf-8"))
            for idx, q in enumerate(query_stmts, start=1):
                cur.execute(q)
                cols = [d[0] for d in cur.description]
                rows = cur.fetchall()
                output_lines.append(f"\n--- Query {idx} ---")
                output_lines.append(" | ".join(cols))
                for r in rows:
                    output_lines.append(" | ".join(str(x) for x in r))

    OUT_FILE.write_text("\n".join(output_lines), encoding="utf-8")
    print("Saved genuine Oracle output to:", OUT_FILE)


if __name__ == "__main__":
    main()
