
from pathlib import Path

import pandas as pd
import bcrypt
import sqlite3

from app_model.db import connect_db
from app_model.users import generate_hash, login_user

PATH = Path(__file__).parent / "DATA" / "raw.csv"

if __name__ == "__main__":
    conn = connect_db()
