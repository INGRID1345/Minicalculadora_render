import streamlit as st
import pandas as pd
from datetime import datetime

# ---------------------------
# CONFIG
# ---------------------------
st.set_page_config(
    page_title="Calculadora Inteligente de Presupuesto",
    page_icon="📊",
    layout="wide"
)

# ---------------------------
# CSS (FIX: texto visible SIEMPRE)
# ---------------------------
st.markdown(
    """
<style>
/* Fondo general */
.stApp {
    background: radial-gradient(circle at 20% 10%, rgba(56,189,248,0.15), transparent 40%),
                radial-gradient(circle at 80% 30%, rgba(34,197,94,0.12), transparent 35%),
                linear-gradient(180deg, #0b1220, #060a12);
    color: #e5e7eb;
}

/* Títulos */
h1, h2, h3, h4, h5, h6, p, label, span, div {
    color: #e5e7eb !important;
}

/* Card look */
.block-container {
    padding-top: 2rem;
}

/* Inputs: fondo oscuro + texto claro */
div[data-baseweb="input"] input,
div[data-baseweb="input"] input:focus,
div[data-baseweb="input"] input:hover,
div[data-baseweb="textarea"] textarea,
div[data-baseweb="textarea"] textarea:focus,
div[data-baseweb="textarea"] textarea:hover,
div[data-baseweb="select"] > div {
    background-color: #0f172a !important;
    color: #e5e7eb !important;
    border: 1px solid rgba(148, 163, 184, 0.25) !important;
}

/* Placeholder visible */
div[data-baseweb="input"] input::placeholder,
div[data-baseweb="textarea"] textarea::placeholder {
    color: rgba(226, 232, 240, 0.65) !important;
}

/* Labels del form (para que no “desaparezcan”) */
.stNumberInput label, .stTextInput label, .stSelectbox label {
    color: #e5e7eb !important;
    font-weight: 600 !important;
}

/* Botón principal del form: SIEMPRE visible */
div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #2563eb, #06b6d4) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 1rem !important;
    font-weight: 700 !important;
    box-shadow: 0 10px 25px rgba(37,99,235,0.22) !important;
}

/* Hover */
div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #0891b2) !important;
    color: #ffffff !important;
    transform: translateY(-1px);
}

/* Focus */
div.stButton > button:focus,
div.stFormSubmitButton > button:focus {
    outline: 2px solid rgba(56, 189, 248, 0.65) !important;
    outline-offset: 2px !important;
    color: #ffffff !important;
}

/* Disabled (cuando el form aún no se manda) */
div.stButton > button:disabled,
div.stFormSubmitButton > button:disabled {
    background: rgba(148,163,184,0.25) !important;
    color: rgba(255,255,255,0.85) !important;
    border: 1px solid rgba(148,163,184,0.25) !important;
    box-shadow: none !important;
}

/* Botones secundarios (limpiar/descargar) */
div[data-testid="stDownloadButton"] > button {
    background: linear-gradient(90deg, #16a34a, #22c55e) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 1rem !important;
    font-weight: 800 !important;
}

div[data-testid="stDownloadButton"] > button:hover {
    background: linear-gradient(90deg, #15803d, #16a34a) !important;
}

hr {
    border-color: rgba(148, 163, 184, 0.15) !important;
}

/* Tabla */
div[data-testid="stDataFrame"] {
    background: rgba(15, 23, 42, 0.55) !important;
    border: 1px solid rgba(148, 163, 184, 0.15) !important;
    border-radius: 12px !important;
    padding: 0.5rem !important;
}
</style>
""",
    unsafe_allow_html=True
)

# ---------------------------
# SESSION STATE
# ---------------------------
if "historial" not in st.session_state:
    st.session_state.historial = pd.DataFrame(columns=[
        "Fecha",
        "Ingreso (L)",
        "Gastos fijos (L)",
        "Gastos variables (L)",
        "Ahorro meta (L)",
        "Total gastos (L)",
        "Balance (L)"
    ])

def limpiar_historial():
    st.session_state.historial = st.session_state.historial.iloc[0:0]
    st.success("Historial eliminado.")

# ---------------------------
# UI
# ---------------------------
st.title("📊 Calculadora Inteligente de Presupuesto")
st.caption("Apoyo para decisiones personales y estudiantiles")

with st.form("form_presupuesto", clear_on_submit=False):
    c1, c2 = st.columns(2)

    with c1:
        ingreso = st.number_input("Ingreso mensual (L)", min_value=0.0, step=10.0, value=200.0, format="%.2f")
        gastos_fijos = st.number_input("Gastos fijos (L) (alquiler, transporte, etc.)", min_value=0.0, step=10.0, value=50.0, format="%.2f")

    with c2:
        gastos_variables = st.number_input("Variables de Gastos (L)", min_value=0.0, step=10.0, value=50.0, format="%.2f")
        ahorro_meta = st.number_input("Ahorro meta mensual (L)", min_value=0.0, step=10.0, value=50.0, format="%.2f")

    submitted = st.form_submit_button("✅ Calcular y guardar")

# ---------------------------
# VALIDACIÓN + CÁLCULO
# ---------------------------
if submitted:
    # Validación básica (no negativos ya está con min_value, pero validamos vacíos/lógica)
    if ingreso <= 0:
        st.error("El ingreso debe ser mayor que 0.")
    else:
        total_gastos = gastos_fijos + gastos_variables + ahorro_meta
        balance = ingreso - total_gastos

        # Mensaje interpretativo (decisión)
        if balance < 0:
            st.error("⚠️ Estás gastando más de lo que ingresas. Reduce gastos variables o baja tu meta de ahorro por ahora.")
        elif balance == 0:
            st.warning("🟡 Estás en punto cero: no queda margen. Ajusta un poco gastos o ahorro para respirar.")
        else:
            st.success("✅ Vas bien: te queda margen después de gastos y ahorro. Puedes crear un fondo de emergencia.")

        nueva_fila = {
            "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Ingreso (L)": float(ingreso),
            "Gastos fijos (L)": float(gastos_fijos),
            "Gastos variables (L)": float(gastos_variables),
            "Ahorro meta (L)": float(ahorro_meta),
            "Total gastos (L)": float(total_gastos),
            "Balance (L)": float(balance),
        }

        st.session_state.historial = pd.concat(
            [st.session_state.historial, pd.DataFrame([nueva_fila])],
            ignore_index=True
        )

st.markdown("---")

# ---------------------------
# HISTORIAL + TABLA
# ---------------------------
st.subheader("🧾 Historial (pandas + tabla)")
st.dataframe(st.session_state.historial, use_container_width=True, hide_index=True)

# Métricas
colA, colB, colC = st.columns(3)

if not st.session_state.historial.empty:
    ultimo = st.session_state.historial.iloc[-1]
    colA.metric("Último ingreso (L)", f"{ultimo['Ingreso (L)']:.1f}")
    colB.metric("Últimos gastos (L)", f"{ultimo['Total gastos (L)']:.1f}")
    colC.metric("Saldo final (L)", f"{ultimo['Balance (L)']:.1f}")
else:
    colA.metric("Último ingreso (L)", "0.0")
    colB.metric("Últimos gastos (L)", "0.0")
    colC.metric("Saldo final (L)", "0.0")

# Botones: limpiar + descargar
c1, c2 = st.columns(2)

with c1:
    if st.button("🧹 Limpiar historial"):
        limpiar_historial()

with c2:
    if not st.session_state.historial.empty:
        st.download_button(
            "⬇️ Descargar historial CSV",
            data=st.session_state.historial.to_csv(index=False).encode("utf-8"),
            file_name="historial_presupuesto.csv",
            mime="text/csv"
        )
    else:
        st.info("Aún no hay registros en el historial.")

# Tip final
st.caption("✨ Consejo: si tu balance es negativo, ajusta primero gastos variables y luego tu meta de ahorro. Estrategia > impulso.")
