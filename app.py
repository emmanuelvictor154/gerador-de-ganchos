import streamlit as st
import random

st.set_page_config(page_title="Hook Generator Pro", page_icon="✨")

st.title("✨ Gerador de Ganchos Virais")
st.write("Desenvolvido por Victor (SI) 🚀")
st.write("Gere títulos dinâmicos e inteligentes para reter a atenção nos primeiros 3 segundos.")

tema = st.text_input("Qual o assunto do vídeo de hoje?", placeholder="Ex: Looks de inverno, Estilos musicais...")

# Banco de Dados de Estruturas Inteligentes (Dicionários em Python)
estruturas = {
    "moda_estilo_beleza": [
        "😮 O erro secreto no seu visual que destrói qualquer look de {tema}...",
        "🔥 Alerta: Pare de se vestir assim se você quer dominar {tema}!",
        "💡 Segredo de Estilo: Como montar um conceito de {tema} em 30 segundos.",
        "🚨 Se você gosta de {tema}, pare o feed e assista esse vídeo urgente!"
    ],
    "musica_arte_entretenimento": [
        "😮 A verdade oculta sobre {tema} que o algoritmo tenta esconder de você...",
        "🔥 Opinião polêmica: Por que a maioria das pessoas erra feio ao julgar {tema}?",
        "💡 Guia rápido: Como descobrir seu padrão favorito de {tema} hoje.",
        "🚨 O maior perigo oculto na cultura de {tema} que ninguém te avisa."
    ],
    "geral": [
        "😮 Eu passei semanas estudando {tema} e descobri isso aqui...",
        "🔥 Se você faz isso em {tema}, sinto informar que seu vídeo vai flopar!",
        "💡 3 truques práticos sobre {tema} para mudar sua rotina ainda hoje.",
        "🚨 O guia definitivo de {tema} que você não sabia que precisava assistir."
    ]
}

if st.button("Gerar Ganchos Magnéticos 🔥"):
    if tema:
        with st.spinner("Analisando o algoritmo local..."):
            tema_minusculo = tema.lower()
            
            # Lógica de SI: Identifica palavras-chave para mudar a estrutura da frase completamente
            if "look" in tema_minusculo or "inverno" in tema_minusculo or "moda" in tema_minusculo or "roupa" in tema_minusculo:
                lista_escolhida = estruturas["moda_estilo_beleza"]
            elif "música" in tema_minusculo or "musica" in tema_minusculo or "estilo" in tema_minusculo or "som" in tema_minusculo:
                lista_escolhida = estruturas["musica_arte_entretenimento"]
            else:
                lista_escolhida = estruturas["geral"]
            
            # Embaralha as opções para nunca entregar a mesma ordem
            ganchos = list(lista_escolhida)
            random.shuffle(ganchos)
            
            st.success("Ganchos estruturados com exclusividade:")
            for g in ganchos:
                st.write(g.format(tema=tema))
    else:
        st.warning("Por favor, digite um assunto antes de gerar!")
