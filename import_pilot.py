"""One-time local import from the default Phase 1, 2, 3 or 4 setup. Never overwrite either project."""

import os
import shutil
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path


def transfer(source: Path, dest: Path):
    source = source.resolve()
    dest = dest.resolve()
    env = source / ".env"
    database = source / "nightwatch.db"
    if source == dest or not env.is_file() or not database.is_file():
        raise ValueError(
            "Choose the old cyber-saas folder containing .env and nightwatch.db."
        )
    files = (".env", "nightwatch.db")
    for name in (
        *files,
        "nightwatch.db-wal",
        "nightwatch.db-shm",
        "nightwatch.db-journal",
    ):
        if os.path.lexists(dest / name):
            raise ValueError(
                "The new folder already has local data. Use a fresh extraction."
            )
    config = env.read_text(encoding="utf-8-sig").splitlines()
    if "DB_PATH=nightwatch.db" not in config or not any(
        line.startswith("SIGNING_SECRET=") and len(line) > 46 for line in config
    ):
        raise ValueError(
            "Expected the default Phase 1, 2, 3 or 4 configuration. No data has been changed."
        )
    with tempfile.TemporaryDirectory(dir=dest) as tmp:
        stage = Path(tmp)
        with (
            closing(sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)) as src,
            closing(sqlite3.connect(stage / "nightwatch.db")) as dst,
        ):
            src.backup(dst)
            if (
                dst.execute("PRAGMA integrity_check").fetchall() != [("ok",)]
                or dst.execute("PRAGMA foreign_key_check").fetchone()
            ):
                raise ValueError("Source database did not pass its integrity check.")
            dst.execute("SELECT count(*) FROM audit_heads")
            dst.execute("SELECT count(*) FROM owners")
            dst.execute("SELECT count(*) FROM devices")
            dst.execute("SELECT count(*) FROM endpoint_events")
            dst.execute("PRAGMA journal_mode=DELETE")
            dst.execute("DELETE FROM sessions")
            dst.execute(
                "UPDATE devices SET invitation=NULL,expires=0 WHERE seen IS NULL"
            )
            dst.commit()
        shutil.copyfile(env, stage / ".env")
        created = []
        try:
            for name in files:
                with (
                    (stage / name).open("rb") as input_file,
                    (dest / name).open("xb") as out,
                ):
                    created.append(dest / name)
                    shutil.copyfileobj(input_file, out)
        except OSError:
            for path in created:
                path.unlink(missing_ok=True)
            raise


if __name__ == "__main__":
    import tkinter
    from tkinter.filedialog import askdirectory

    root = tkinter.Tk()
    root.withdraw()
    choice = askdirectory(
        title="Choose the previous cyber-saas folder", mustexist=True
    )
    root.destroy()
    if choice:
        try:
            transfer(Path(choice), Path(__file__).resolve().parent)
        except (ValueError, sqlite3.Error, OSError) as exc:
            raise SystemExit(str(exc)) from exc
        print(
            "Import complete. Start the new server and sign in with your existing account."
        )
    else:
        print("Cancelled. No files copied.")
