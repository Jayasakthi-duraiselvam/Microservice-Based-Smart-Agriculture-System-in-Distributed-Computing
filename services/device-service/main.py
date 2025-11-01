from fastapi import FastAPI
from pydantic import BaseModel
try:
    # SQLAlchemy imports
    from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData
except Exception as e:
    raise ImportError(
        "SQLAlchemy is required to run this service.\n"
        "Install it with: python -m pip install sqlalchemy\n"
        f"Original import error: {e}"
    )

app = FastAPI(title="Device Service")

# SQLite database file (stored next to this file)
DATABASE_URL = "sqlite:///smartagri.db"
engine = create_engine(DATABASE_URL, future=True)
metadata = MetaData()

# Devices table
devices = Table(
    "devices",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String),
    Column("type", String),
    Column("location", String),
)

# Create tables if they don't exist
metadata.create_all(engine)


# Pydantic model
class Device(BaseModel):
    name: str
    type: str
    location: str


# Add a device
@app.post("/devices")
def add_device(device: Device):
    with engine.begin() as conn:  # begin() ensures commit
        conn.execute(devices.insert().values(
            name=device.name,
            type=device.type,
            location=device.location,
        ))
    return {"message": "Device added successfully"}


# List all devices
@app.get("/devices")
def get_devices():
    with engine.connect() as conn:
        result = conn.execute(devices.select()).all()
    # SQLAlchemy 2.0 Row objects expose _mapping for dict-like access
    return [dict(r._mapping) for r in result]


if __name__ == "__main__":
    # Allow running `python main.py` for quick local tests
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)
