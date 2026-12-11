def test_socios_sin_dni_nulo(cursor):
    cursor.execute("SELECT COUNT(*) FROM Socios.Socio WHERE Dni IS NULL")
    nulos = cursor.fetchone()[0]
    assert nulos == 0, f"Se encontraron {nulos} socios con Dni NULL"


def test_no_hay_dni_duplicados(cursor):
    cursor.execute("""
        SELECT Dni
        FROM Socios.Socio
        WHERE Dni IS NOT NULL
        GROUP BY Dni
        HAVING COUNT(*) > 1
    """)
    duplicados = [row[0] for row in cursor.fetchall()]
    assert not duplicados, f"DNI duplicados encontrados: {duplicados}"