import json
import ollama

SYSTEM_PROMPT = """Eres un experto en Reclutamiento y Selección Técnico. 
Tu tarea es analizar un CV en función de la descripción de un puesto (JD).

RESPONDE ÚNICAMENTE EN FORMATO JSON VÁLIDO con la siguiente estructura exacta:
{
  "candidato": "Nombre detectado en el CV o Nombre del Archivo",
  "match_percentage": 85,
  "resumen_cv": "Resumen conciso del perfil (máximo 3 oraciones).",
  "fortalezas": ["Punto 1", "Punto 2"],
  "debilidades": ["Punto 1", "Punto 2"],
  "veredicto_entrevista": "RECOMENDADO" | "DUDA" | "NO RECOMENDADO",
  "comparativa_mercado": "Análisis conciso de cómo se posiciona el candidato respecto al mercado global para esta posición."
}
"""

def evaluate_single_cv(cv_text: str, filename: str, job_desc: str, model_name: str) -> dict:
    prompt = f"""
DESCRIPCIÓN DEL PUESTO (JD):
{job_desc}

---
CV DEL CANDIDATO ({filename}):
{cv_text}
"""
    try:
        response = ollama.chat(
            model=model_name,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            options={
                "temperature": 0.1,
                "num_predict": 600
            },
            format="json"
        )
        data = json.loads(response['message']['content'])
        data['filename'] = filename
        return data
    except Exception as e:
        return {
            "filename": filename,
            "candidato": filename,
            "match_percentage": 0,
            "resumen_cv": f"Error en procesamiento: {str(e)}",
            "fortalezas": [],
            "debilidades": ["Error de lectura u Ollama"],
            "veredicto_entrevista": "NO RECOMENDADO",
            "comparativa_mercado": "N/A"
        }

