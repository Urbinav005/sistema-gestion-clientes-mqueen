# Colores de la aplicación (los mismos de la web) y la hoja de estilos QSS que se aplica a todo.
# Los widgets con estilo propio se marcan con setObjectName (por ejemplo "BotonPrincipal").
from PySide6.QtGui import QFont, QFontDatabase

BARRA = "#172130"
BARRA_ACTIVA = "#243045"
ACENTO = "#F56329"
# Botones principales y enlaces: contraste 5.18:1 con blanco (A10)
ACENTO_TEXTO = "#C2410C"
ACENTO_TEXTO_OSCURO = "#9A3412"
FONDO = "#F5F7FA"
TARJETA = "#FFFFFF"
TABLA_ENCABEZADO = "#F7FAFC"
TEXTO = "#172130"
TEXTO_GRIS = "#6B7585"
TEXTO_BARRA_GRIS = "#9AA5B5"
BORDE = "#E4E8EE"

VERDE_FONDO = "#E3F5EB"
VERDE_TEXTO = "#1E7A46"
AMARILLO_FONDO = "#FCF5DE"
AMARILLO_TEXTO = "#9A6A00"
ROJO_FONDO = "#FCEBEB"
ROJO_TEXTO = "#B42323"
AZUL_FONDO = "#E8F2FC"
AZUL_TEXTO = "#1F5FAE"

# Fondo y texto de cada tono (tarjetas, etiquetas y mensajes)
TONOS = {
    "azul": (AZUL_FONDO, AZUL_TEXTO),
    "verde": (VERDE_FONDO, VERDE_TEXTO),
    "amarillo": (AMARILLO_FONDO, AMARILLO_TEXTO),
    "rojo": (ROJO_FONDO, ROJO_TEXTO),
    "naranja": ("#FFF0E5", ACENTO_TEXTO),
}

HOJA_DE_ESTILOS = f"""
QWidget {{
    color: {TEXTO};
    font-size: 13px;
}}

QMainWindow, #Fondo, QDialog {{
    background: {FONDO};
}}

/* ---------- Barra lateral ---------- */

#BarraLateral, #PanelLogin {{
    background: {BARRA};
}}

#BarraLateral QLabel, #PanelLogin QLabel {{
    color: #FFFFFF;
}}

#Logo {{
    background: {ACENTO};
    color: #FFFFFF;
    border-radius: 8px;
    font-size: 18px;
    font-weight: 700;
}}

#MarcaNombre {{
    font-size: 14px;
    font-weight: 700;
}}

#BarraLateral #MarcaSub, #BarraLateral #MenuTitulo, #BarraLateral #AdminSub, #PanelLogin #MarcaSub {{
    color: {TEXTO_BARRA_GRIS};
    font-size: 10px;
}}

#BarraLateral #MenuTitulo {{
    font-size: 11px;
    font-weight: 600;
}}

#Separador {{
    background: #3A4558;
    max-height: 1px;
    min-height: 1px;
}}

#MenuOpcion {{
    background: transparent;
    color: #FFFFFF;
    border: none;
    border-left: 3px solid transparent;
    border-radius: 8px;
    padding: 11px 14px;
    text-align: left;
    font-size: 14px;
}}

#MenuOpcion:hover {{
    background: {BARRA_ACTIVA};
}}

#MenuOpcion:checked {{
    background: {BARRA_ACTIVA};
    border-left: 3px solid {ACENTO};
}}

#AdminIniciales {{
    background: {BARRA_ACTIVA};
    border-radius: 18px;
    font-size: 12px;
    font-weight: 700;
}}

#AdminNombre {{
    font-weight: 600;
}}

/* ---------- Barra superior ---------- */

#BarraSuperior {{
    background: {TARJETA};
    border-bottom: 1px solid {BORDE};
}}

#Ubicacion {{
    color: {TEXTO_GRIS};
    font-size: 14px;
}}

#NombreAdmin {{
    font-weight: 600;
}}

/* ---------- Textos ---------- */

#Titulo {{
    color: {BARRA};
    font-size: 24px;
    font-weight: 700;
}}

#Subtitulo, #TextoGris {{
    color: {TEXTO_GRIS};
    font-size: 13px;
}}

#TituloTarjeta {{
    font-size: 16px;
    font-weight: 600;
}}

#ErrorCampo {{
    color: {ROJO_TEXTO};
    font-size: 12px;
}}

#Ayuda {{
    color: {TEXTO_GRIS};
    font-size: 12px;
}}

#Etiqueta {{
    font-weight: 600;
}}

/* ---------- Tarjetas ---------- */

#Tarjeta {{
    background: {TARJETA};
    border: 1px solid {BORDE};
    border-radius: 12px;
}}

#TarjetaTitulo {{
    color: {TEXTO_GRIS};
}}

#TarjetaValor {{
    font-size: 24px;
    font-weight: 700;
}}

#TarjetaSubtitulo {{
    color: {TEXTO_GRIS};
    font-size: 12px;
}}

/* ---------- Botones ---------- */

#BotonPrincipal {{
    background: {ACENTO_TEXTO};
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 9px 18px;
    font-weight: 600;
}}

#BotonPrincipal:hover {{
    background: {ACENTO_TEXTO_OSCURO};
}}

#BotonPrincipal:disabled {{
    background: #D9946F;
}}

#BotonSecundario {{
    background: {TARJETA};
    color: {TEXTO};
    border: 1px solid {BORDE};
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
}}

#BotonSecundario:hover {{
    background: {TABLA_ENCABEZADO};
}}

#BotonEnlace, #BotonPeligro {{
    background: transparent;
    border: none;
    padding: 2px 6px;
    font-weight: 600;
}}

#BotonEnlace {{
    color: {ACENTO_TEXTO};
}}

#BotonPeligro {{
    color: {ROJO_TEXTO};
}}

#BotonEnlace:hover, #BotonPeligro:hover {{
    text-decoration: underline;
}}

/* ---------- Tira de la semana (agenda) ---------- */

#DiaSemana {{
    background: {FONDO};
    border: 1px solid {BORDE};
    border-radius: 10px;
    padding: 10px 12px;
    text-align: left;
    font-size: 13px;
}}

#DiaSemana:hover {{
    border: 1px solid {ACENTO};
}}

#DiaSemana:checked {{
    background: #FFF0E5;
    border: 1px solid #FFF0E5;
    color: {ACENTO_TEXTO};
    font-weight: 700;
}}

#Seccion {{
    font-size: 15px;
    font-weight: 600;
}}

#Nota {{
    color: {TEXTO_GRIS};
    font-size: 13px;
}}

/* ---------- Campos ---------- */

QLineEdit, QPlainTextEdit, QComboBox, QDateEdit, QTimeEdit, QSpinBox {{
    background: #FFFFFF;
    border: 1px solid {BORDE};
    border-radius: 8px;
    padding: 8px 10px;
}}

QComboBox::drop-down {{
    border: none;
    width: 24px;
}}

QLineEdit:focus, QPlainTextEdit:focus, QComboBox:focus {{
    border: 1px solid {ACENTO};
}}

/* ---------- Tabla ---------- */

QTableWidget {{
    background: {TARJETA};
    border: none;
    gridline-color: {BORDE};
    selection-background-color: {AZUL_FONDO};
    selection-color: {TEXTO};
}}

QHeaderView::section {{
    background: {TABLA_ENCABEZADO};
    color: {TEXTO_GRIS};
    border: none;
    padding: 10px 8px;
    font-size: 11px;
    font-weight: 600;
}}
"""


def fuente_de_la_aplicacion():
    """Inter si está instalada; si no, la del sistema (Segoe UI en Windows)."""
    familias = QFontDatabase.families()
    nombre = "Inter" if "Inter" in familias else "Segoe UI"
    return QFont(nombre, 10)
