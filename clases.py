import pandas as pd
import plotly.express as px
import time

# --- Cargar datos ---
df = pd.read_csv("clases.csv", encoding="utf-8-sig")

# --- Limpieza básica ---
df = df.dropna(subset=["recclass", "zone_type", "Impactos"])

# --- Crear el Treemap ---
fig = px.treemap(
    df,
    path=["recclass", "zone_type"],  # Jerarquía: Clase → Zona
    values="Impactos",
    color="zone_type",
    color_discrete_map={
        "Desierto": "#2196F3",
        "Remoto": "#0D47A1",
        "Rural": "#F57C00",
        "Urbano": "#6A1B9A"
    },
    title="Treemap de Clases de Meteoritos y zona"
)

# --- Ajustes visuales (idénticos a los dashboards anteriores) ---
fig.update_layout(
    template="plotly_white",
    margin=dict(t=80, l=50, r=50, b=50),
    title=dict(
        x=0.5,
        xanchor="center",
        font=dict(size=22)
    ),
    font=dict(family="Segoe UI", size=14),
    legend=dict(
        title_text="zone_type",
        orientation="h",
        yanchor="top",
        y=-0.18,            # 🔧 espacio para evitar apilamiento
        xanchor="center",
        x=0.5,
        bgcolor="rgba(255,255,255,0.8)",
        traceorder="normal"
    )
)

# --- Mostrar sin zoom manual ---
fig.show(config={
    "displaylogo": False,
    "scrollZoom": False,   # 👈 evita zoom accidental
    "responsive": False,   # 👈 evita render pequeño
    "fullscreen": True
})

# --- Exportar como index.html (pantalla completa real y fija) ---
html = fig.to_html(
    include_plotlyjs="cdn",
    full_html=True,
    config={
        "displaylogo": False,
        "scrollZoom": False,
        "responsive": False
    },
    default_width="100%",
    default_height="100%"
)

# Forzar estilos CSS + desactivar caché
html = html.replace(
    "<body>",
    f"<body style='margin:0;overflow:hidden;background-color:white;'>"
    f"<meta http-equiv='Cache-Control' content='no-cache, no-store, must-revalidate'/>"
    f"<meta http-equiv='Pragma' content='no-cache'/>"
    f"<meta http-equiv='Expires' content='0'/>"
    f"<div id='chart_{int(time.time())}' style='width:100vw;height:100vh;position:fixed;top:0;left:0;'>"
)
html = html.replace("</body>", "</div></body>")

# 🔧 Forzar recalculo del tamaño (evita “miniatura”)
html = html.replace(
    "</div></body>",
    "<script>window.addEventListener('load',()=>{setTimeout(()=>window.dispatchEvent(new Event('resize')),300);});</script></div></body>"
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✅ Dashboard exportado como 'index.html'")
