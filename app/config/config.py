import os
from dotenv import load_dotenv

load_dotenv()


class CONFIG:
    DB_CREDENTIAL = os.getenv("DB_CREDENTIAL")
