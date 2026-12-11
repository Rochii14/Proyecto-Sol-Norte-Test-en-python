import pytest

ROL = "Administrativo_De_Cobranza"

PERMISOS_ESPERADOS = [
    ("Facturacion.MedioDePago", ["SELECT"]),
    ("Facturacion.Cuota", ["SELECT", "UPDATE"]),
    ("Facturacion.Factura", ["SELECT", "UPDATE"]),
    ("Facturacion.Pago", ["SELECT", "INSERT", "UPDATE"]),
    ("Facturacion.Reembolso", ["SELECT", "INSERT", "UPDATE"]),
    ("Socios.Cuenta", ["SELECT", "INSERT", "UPDATE"]),
]


def test_existe_rol_administrativo_de_cobranza(cursor):
    cursor.execute(
        """
        SELECT 1
        FROM sys.database_principals
        WHERE name = ? AND type = 'R'
        """,
        (ROL,),
    )
    assert cursor.fetchone() is not None, f"No existe el rol de base de datos '{ROL}'"


@pytest.mark.parametrize("objeto,permisos", PERMISOS_ESPERADOS)
def test_permisos_rol_administrativo_de_cobranza(cursor, objeto, permisos):
    for permiso in permisos:
        cursor.execute(
            """
            SELECT HAS_PERMS_BY_NAME(?, 'OBJECT', ?, ?, 'DATABASE')
            """,
            (objeto, permiso, ROL),
        )
        tiene_permiso = cursor.fetchone()[0]
        assert tiene_permiso == 1, (
            f"El rol '{ROL}' no tiene permiso {permiso} sobre '{objeto}'"
        )
        
