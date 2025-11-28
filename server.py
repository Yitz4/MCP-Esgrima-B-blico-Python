# server.py
import os
from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CARPETA_MD = os.path.join(BASE_DIR, "mis_archivos")

# Crear servidor MCP
mcp = FastMCP("esgrima-mcp", "1.0.0")

# --- TOOL: ping ---
@mcp.tool()
def ping() -> dict:
    return {"pong": True}

# --- TOOL: listar_archivos ---
@mcp.tool()
def listar_archivos() -> dict:
    """Lista archivos .md disponibles en la carpeta 'mis_archivos'."""
    if not os.path.exists(CARPETA_MD):
        return {"archivos": []}

    archivos = [f for f in os.listdir(CARPETA_MD) if f.endswith(".md")]
    return {"archivos": archivos}


# --- TOOL: leer_archivo ---
@mcp.tool()
def leer_archivo(nombre: str) -> dict:
    """Lee un archivo .md dentro de 'mis_archivos' por nombre."""
    filepath = os.path.join(CARPETA_MD, nombre)

    if not os.path.exists(filepath):
        return {"error": f"El archivo '{nombre}' no existe."}

    with open(filepath, "r", encoding="utf-8") as f:
        contenido = f.read()

    return {"contenido": contenido}

# --- Iniciar servidor STDIO ---
if __name__ == "__main__":
    mcp.run()
