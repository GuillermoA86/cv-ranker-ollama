import streamlit as st
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
from utils.pdf_parser import extract_text_from_pdf
from utils.evaluator import evaluate_single_cv

st.set_page_config(page_title="AI CV Ranker", page_icon="🎯", layout="wide")

st.title("🎯 AI CV Screening Agent (Ollama)")
st.caption("Filtra, evalúa y clasifica candidatos masivamente en local.")

# Sidebar - Configuración
with st.sidebar:
    st.header("⚙️ Configuración")
    model_name = st.text_input("Modelo de Ollama", value="qwen2.5:3b")
    # Hilos fijos a 4 para estabilidad
    max_workers = 4
    #max_workers = st.slider("Hilos de procesamiento en paralelo", 1, 8, 4)

# Inputs principales
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Descripción del Puesto (JD)")
    example_jd = """REQUISITOS INDISPENSABLES:
- 3+ años con Python y SQL.
- Experiencia en despliegue de modelos ML en Azure o AWS.
- Docker y arquitecturas microservicios.

REQUISITOS DESEABLES:
- Conocimiento de Ollama / LLMs locales.
- Experiencia con FastAPI y Streamlit.
- Inglés avanzado."""
    
    job_description = st.text_area("Ingresa la descripción y requisitos:", value=example_jd, height=300)

with col2:
    st.subheader("2. Cargar CVs (PDF / TXT)")
    uploaded_files = st.file_uploader(
        "Selecciona hasta 100 CVs", 
        type=["pdf", "txt"], 
        accept_multiple_files=True
    )

if st.button("🚀 Evaluar y Clasificar Candidatos", type="primary", use_container_width=True):
    if not job_description.strip():
        st.error("Por favor ingresa la descripción del puesto.")
    elif not uploaded_files:
        st.error("Por favor carga al menos un CV.")
    else:
        results = []
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        total_files = len(uploaded_files)
        
        def process_file(file):
            if file.name.endswith(".pdf"):
                text = extract_text_from_pdf(file)
            else:
                text = file.read().decode("utf-8", errors="ignore")
            
            if not text:
                return {
                    "filename": file.name, "candidato": file.name, "match_percentage": 0,
                    "resumen_cv": "Archivo vació o ilegible.", "fortalezas": [], "debilidades": [],
                    "veredicto_entrevista": "NO RECOMENDADO", "comparativa_mercado": "N/A"
                }
            return evaluate_single_cv(text, file.name, job_description, model_name)

        status_text.text(f"Procesando {total_files} CVs en paralelo...")
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = [executor.submit(process_file, f) for f in uploaded_files]
            for idx, future in enumerate(futures):
                res = future.result()
                results.append(res)
                progress_bar.progress((idx + 1) / total_files)

        status_text.success("¡Evaluación completada!")

        # Guardar en sesión
        st.session_state["results"] = sorted(results, key=lambda x: x["match_percentage"], reverse=True)

# Renderizado de Resultados
if "results" in st.session_state:
    results = st.session_state["results"]
    
    st.markdown("---")
    st.header("📊 Tabla Resumen Ranking")

    # Formatear Dataframe
    df_data = []
    for r in results:
        match = r.get("match_percentage", 0)
        veredicto = r.get("veredicto_entrevista", "NO RECOMENDADO")
        
        # Semaforización
        if match >= 85 and veredicto == "RECOMENDADO":
            status = "🟢 Avanza"
        elif match >= 65:
            status = "🟡 Duda / Revisar"
        else:
            status = "🔴 Rechazado"
            
        df_data.append({
            "Estatus": status,
            "Candidato": r.get("candidato"),
            "Match (%)": f"{match}%",
            "Veredicto": veredicto,
            "Resumen": r.get("resumen_cv"),
            "Archivo": r.get("filename")
        })


    df = pd.DataFrame(df_data)
    # Ajustar el índice para que empiece en 1 en lugar de 0
    df.index = range(1, len(df) + 1)
    st.dataframe(df, use_container_width=True)

    # Detalle de cada candidato
    st.header("🔍 Detalle por Candidato")
    for r in results:
        with st.expander(f"{r.get('candidato')} — Match: {r.get('match_percentage')}% ({r.get('veredicto_entrevista')})"):
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**💪 Fortalezas:**")
                for f in r.get("fortalezas", []):
                    st.write(f"- {f}")
            with c2:
                st.markdown("**⚠️ Debilidades / Brechas:**")
                for d in r.get("debilidades", []):
                    st.write(f"- {d}")
            
            st.markdown(f"**🌐 Comparativa con el Mercado:** {r.get('comparativa_mercado')}")