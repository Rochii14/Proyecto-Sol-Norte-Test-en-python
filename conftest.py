# disponible para todos los test.
import pytest
import pyodbc

CONEXION = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-ENBQGLF;DATABASE=Com5600G08;"
    "Trusted_Connection=yes;TrustServerCertificate=yes;"
)

@pytest.fixture
def cursor():
    conn = pyodbc.connect(CONEXION, autocommit=False)
    cur = conn.cursor()
    yield cur
    conn.rollback() #deshace todo lo que haga cada test sin modificar la base, definitivamente.
    conn.close()