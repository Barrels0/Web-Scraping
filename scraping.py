#streamlit run scraping.py
import streamlit as st
import pandas as pd
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="Rastreador de Notícias", layout="wide")
st.title("🕷️ Web Scraper - Tech News")
st.write("Um robô que entra no site Hacker News, raspa as principais notícias de tecnologia e organiza para você.")
st.divider()

if st.button("Raspar Notícias Agora", type="primary"):
    with st.spinner("O robo esta navegando no site invisivelmente..."):
        url = "https://news.ycombinator.com/"

        try: 
            resposta = requests.get(url)

            if resposta.status_code == 200:
                site_fatiado = BeautifulSoup(resposta.text, "html.parser") #Transformamos a página inteira em um objeto que o Python consegue ler

                noticia_html = site_fatiado.find_all('span',class_='titleline') #No Hacker News, os títulos ficam dentro de uma tag HTML específica chamada 'titleline'

                lista_noticias = []

                for noticia in noticia_html[:15]:
                    titulo = noticia.find('a').text #pega o texto do link
                    link = noticia.find('a')['href'] #pega a url

                    lista_noticias.append({"Titulo da noticia": titulo, "Link de acesso": link}) #salva no dicionario

                df_noticias = pd.DataFrame(lista_noticias)#transforma em tabela

                st.success("Raspagem concluída com sucesso! Aqui estão as notícias do momento:")

                st.dataframe(
                    df_noticias,
                    use_container_width=True,
                    column_config={
                        "Link de acesso": st.column_config.LinkColumn("Link de acesso")
                    }
                )
                # O parâmetro column_config transforma textos normais em links clicáveis no Streamlit!
            else:
                st.error(f"O site bloqueou nosso acesso. Código: {resposta.status_code}")
        except Exception as e:
            st.error(f"Ocorreu um erro ao tentar conectar: {e}")
