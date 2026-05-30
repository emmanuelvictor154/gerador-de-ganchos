import streamlit as st
import g4f

st.set_page_config(page_title="Hook Generator Pro", page_icon="✨")

st.title("✨ Gerador de Ganchos Virais")
st.write("Desenvolvido por Victor (SI) 🚀")
st.write("Digite o tema do vídeo para gerar títulos que prendem a atenção nos primeiros 3 segundos.")

tema = st.text_input("Qual o assunto do vídeo de hoje?", placeholder="Ex: Looks de inverno, Maquiagem rápida...")

if st.button("Gerar Ganchos Magnéticos 🔥"):
    if tema:
        with st.spinner("Conectando ao servidor de IA..."):
            try:
                # TENTATIVA 1: Chamar a inteligência artificial (Online)
                prompt = f'Crie 4 ganchos curtos e persuasivos para o Instagram Reels sobre: "{tema}". Divida em: Curiosidade, Polêmico, Promessa e Alerta.'
                
                response = g4f.ChatCompletion.create(
                    model=g4f.models.gpt_4o,
                    messages=[{"role": "user", "content": prompt}]
                )
                st.success("Ideias prontas via Inteligência Artificial! 🤖")
                st.write(response)
                
            except Exception:
                # TENTATIVA 2: Sistema de Fallback (Offline) - Se a internet/IA falhar, entrega o resultado estruturado
                st.warning("Servidor principal ocupado! Ativando Banco de Dados local de contingência... ⚡")
                
                gancho_1 = f"😮 CURIOSIDADE: O segredo sobre {tema} que ninguém te conta no Instagram..."
                gancho_2 = f"🔥 POLÊMICO: Pare de fazer isso se você quer melhorar em {tema}!"
                gancho_3 = f"💡 PROMESSA RÁPIDA: Como dominar {tema} gastando menos de 5 minutos por dia."
                gancho_4 = f"🚨 ALERTA: O erro crucial em {tema} que está flopando os seus vídeos."
                
                st.success("Ganchos estruturados com sucesso:")
                st.write(gancho_1)
                st.write(gancho_2)
                st.write(gancho_3)
                st.write(gancho_4)
    else:
        st.warning("Por favor, digite um assunto antes de gerar!")
