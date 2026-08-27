# 🎯 AI CV Screening Agent (Ollama + Streamlit)

Agente de Inteligencia Artificial ejecutable de manera 100% local para la evaluación, clasificación y ranking automatizado de Currículums (CVs) en formato PDF o TXT contra descripciones de puestos técnicos y ejecutivos.

---

## 🚀 Características Principales

- **Privacidad Total:** Los datos de los candidatos no salen de tu infraestructura local.
- **Procesamiento Masivo:** Evalúa desde 1 hasta 100+ CVs de forma paralela.
- **Formato Estructurado:** Ranking automático en tabla con semaforización de coincidencias (🟢 Avanza, 🟡 Duda, 🔴 Rechazado).
- **Análisis Cualitativo:** Extracción de fortalezas, debilidades, resumen del perfil y veredicto de entrevista.
- **Contexto de Mercado:** Evaluación comparativa del perfil candidato frente al estándar de la industria.

---

## 🛠️ Requisitos Previos

- **Python:** Versión 3.10 o superior.
- **Ollama:** Instalado y corriendo en el sistema.
- **RAM Recomendada:** 8 GB mínimo (16 GB recomendado para respuestas ultrarrápidas).

---

## 📦 Guía de Instalación Paso a Paso

### 1. Instalación de Ollama

1. Descarga e instala Ollama según tu sistema operativo desde [ollama.com/download](https://ollama.com/download).
2. Abre tu consola de comandos o terminal y descarga el modelo de inferencia optimizado:

```bash
ollama pull qwen2.5:3b