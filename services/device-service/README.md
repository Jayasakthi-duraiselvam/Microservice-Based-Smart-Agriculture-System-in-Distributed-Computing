# Device Service

This is a minimal FastAPI-based Device Service for the Smart Agri project.

Requirements

- Python 3.8+
- See `requirements.txt` for Python packages

Quickstart (Windows PowerShell)

1. (optional) Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install packages:

```powershell
python -m pip install -r requirements.txt
```

3. Start the service (either):

- Using uvicorn directly:

```powershell
uvicorn main:app --host 127.0.0.1 --port 8001 --reload
```

- Or run the bundled `run.bat` (activates venv if present):

```powershell
.\run.bat
```

Testing

- The `add_device.py` script can be used to POST a sample device to the running server. Adjust URL/port if needed.

Notes

- The SQLite DB file `smartagri.db` will be created next to the service when first run.
- If you get an import error, make sure you installed packages in the same Python interpreter you use to run the service.
