def test_existe_tabla_socio(cursor):
    # cursor.execute("SELECT OBJECT_ID('Socios.Socio')")
    cursor.execute("SELECT OBJECT_ID('Socios.Socio', 'U')")
    assert cursor.fetchone()[0] is not None
    


# 'U': tabla de usuario (User table) -> uso u porque me busca directo la tabla de usuario

# 'V': vista (View)

# 'P': procedimiento almacenado (Stored procedure)

# 'FN': función escalar (Scalar function)

# 'IF' / 'TF': función con valor de tabla (Table-valued function)