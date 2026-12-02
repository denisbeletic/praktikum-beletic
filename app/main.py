import os
import socket
from contextlib import asynccontextmanager

import redis
from dotenv import load_dotenv
from fastapi import FastAPI, Response
from sqlalchemy import (
    Column,
    Integer,
    MetaData,
    Table,
    Text,
    create_engine,
    select,
    text,
)
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError

load_dotenv()   # Čita .env i stavlja sve varijable u okolinu procesa

APP_VERSION = os.getenv("APP_VERSION", "dev")

# ------------------------------ PostgreSQL ------------------------------ #
DATABASE_URL = URL.create(
    "postgresql+psycopg",
    username = os.getenv("POSTGRES_USER", "app"),
    password = os.getenv("POSTGRES_PASSWORD", ""),
    host = os.getenv("POSTGRES_HOST", "localhost"),
    port = int(os.getenv("POSTGRES_PORT", "5432")),
    database = os.getenv("POSTGRES_DB", "app"),
    query = {"connect_timeout": "2"}   # Nakon 2 sekunde ne pokušava se više spajati,
                                       # ovako /health neće visiti kada db ne odgovara
)

engine = create_engine(DATABASE_URL, pool_pre_ping = True)

metadata = MetaData()   # Spremnik sa svim registriranim Table()-ima
recepti = Table(
    "recepti",   # Naslov tablice
    metadata,
    Column("id", Integer, primary_key = True, autoincrement = True),
    Column("naziv", Text, nullable = False),
    Column("sastojci", ARRAY(Text), nullable = False),
    Column("vrijeme_min", Integer, nullable = False)
)

# ------------------------------ Redis ------------------------------ #
cache = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    socket_timeout = 1,
    socket_connect_timeout = 1,
    decode_responses = True
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Kreiraj tablicu ako ne postoji pri pokretanju, inače se aplikacija neće pokrenuti
    metadata.create_all(engine)
    with engine.begin() as connection:
        broj_zapisa = connection.execute(
            text("SELECT COUNT(*) FROM recepti")
        ).scalar_one()   # scalar_one() uzima jednu vrijednost iz rezultata
                         #  i vraća kao Py objekt (broj)
        if broj_zapisa == 0:
            connection.execute(text(
                """
                INSERT INTO recepti (naziv, sastojci, vrijeme_min) VALUES
                ('Palačinke', ARRAY['Brašno', 'Mlijeko', 'Jaja', 'Mineralna voda'], 30),
                ('Caesar salata', ARRAY['Krutoni', 'Parmezan', 'Salata', 'Umak'], 20),
                ('Kiflice', ARRAY['Brašno', 'Jaja', 'Ulje', 'Maslac', 'Šunka', 'Sir'], 60)
                """
            ))
    yield

app = FastAPI(title="praktikum-api", lifespan = lifespan)

@app.get("/")
def root() -> dict:
    """Početna stranica -> poruka, API verzija i rute."""
    return {
        "message": "Dobrodošli na zbirku recepata!",
        "version": APP_VERSION,
        "routes": ["/", "/recipes", "/health"]
    }

@app.get("/recipes")
def recipes() -> dict:
    """Vraća popis svih spremljenih recepata i broj posjeta."""
    visits = cache.incr("visits")   # Ako "visits" postoji u Redis-u on se inkrementira,
                                    # inače se kreira novi
    with engine.connect() as connection:
        redovi = connection.execute(select(recepti)).mappings().all()
    svi_recepti = []
    for red in redovi:
        recept = dict(red)   # db vraća red, pa ga ovdje pretvorimo u rječnik
        svi_recepti.append(recept)
    return {
        "number_of_visits": visits,
        "recipes": svi_recepti,
    }

@app.get("/health")
def health(response: Response) -> dict:
    """Liveness/readiness probe za PostrgreSQL i Redis, inače vraća 503."""
    checks = {"PostgreSQL": "unknown", "Redis": "unknown"}
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        checks["PostgreSQL"] = "ok"
    except SQLAlchemyError:
        checks["PostgreSQL"] = "fail"

    try:
        cache.ping()
        checks["Redis"] = "ok"
    except redis.RedisError:
        checks["Redis"] = "fail"

    status_flag = 0
    status = "UNKNOWN"
    for check in checks.values():
        if check != "ok":
            status_flag = 1

    if status_flag == 0:
        status = "ok"
    else:
        status = "fail"
        response.status_code = 503

    return {"status": status, "host": socket.gethostname(), "checks": checks}
