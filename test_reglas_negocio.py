# def test_alta_socio_lo_inserta(cursor):
#     cursor.execute("EXEC dbo.sp_AltaSocio ?, ?", ("Ana Test", "99999999"))
#     cursor.execute("SELECT COUNT(*) FROM dbo.Socio WHERE dni = '99999999'")
#     assert cursor.fetchone()[0] == 1
from datetime import date
import pyodbc
import pytest

def _ejecutar_insertar_socio(cursor, **overrides):
    datos = {
        "NroSocio": "SOC-1001",
        "Dni": 32123456,
        "Nombre": "Lucía",
        "Apellido": "Méndez",
        "Email": "lucia.mendez@example.com",
        "Fecha_Nac": date(1994, 8, 15),
        "Telf_Contacto": "1144440001",
        "Telf_Contacto_Emergencia": "1144440002",
        "Nombre_O_Social": "Swiss Medical",
        "Nro_Obra_Social": "987654-00",
        "IdGrupoFamiliar": None,
        "IdCategoria": None,
        "NroSocio2": None,
        "Estado": "Activo",
        "Telefono_Emergencia_2": "1144440003",
    }
    datos.update(overrides)

    cursor.execute(
        """
        EXEC Socios.InsertarSocio
            @NroSocio=?, @Dni=?, @Nombre=?, @Apellido=?, @Email=?,
            @Fecha_Nac=?, @Telf_Contacto=?, @Telf_Contacto_Emergencia=?,
            @Nombre_O_Social=?, @Nro_Obra_Social=?, @IdGrupoFamiliar=?,
            @IdCategoria=?, @NroSocio2=?, @Estado=?, @Telefono_Emergencia_2=?
        """,
        tuple(datos.values()),
    )


def test_insertar_socio_ok(cursor):
    _ejecutar_insertar_socio(cursor)

    cursor.execute(
        """
        SELECT Nombre, Apellido, Dni, Estado
        FROM Socios.Socio
        WHERE NroSocio = ?
        """,
        ("SOC-1001",),
    )
    fila = cursor.fetchone()
    assert fila is not None
    assert fila.Nombre == "Lucía"
    assert fila.Apellido == "Méndez"
    assert fila.Dni == 32123456
    assert fila.Estado == "Activo"


def test_insertar_socio_dni_fuera_de_rango_falla(cursor):
    with pytest.raises(pyodbc.IntegrityError):
        _ejecutar_insertar_socio(cursor, NroSocio="SOC-1002", Dni=12345)


def test_insertar_socio_nrosocio_duplicado_falla(cursor):
    _ejecutar_insertar_socio(cursor, NroSocio="SOC-1003")
    with pytest.raises(pyodbc.IntegrityError):
        _ejecutar_insertar_socio(cursor, NroSocio="SOC-1003", Dni=35999888)