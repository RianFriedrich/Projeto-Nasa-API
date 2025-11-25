import requests
import os
from dotenv import load_dotenv


load_dotenv()


def nasa_apod_viewer():

    api_key = os.getenv("NASA_API_KEY", "DEMO_KEY")
    url = "https://api.nasa.gov/planetary/apod"

    params = {
        "api_key": api_key,

    }

    print("--- Contatando a NASA... ---")

    try:

        response = requests.get(url, params=params)
        response.raise_for_status()

        dados = response.json()

        titulo = dados.get('title', 'Sem título')
        data_foto = dados.get('date')
        explicacao = dados.get('explanation')
        url_media = dados.get('url')
        tipo_media = dados.get('media_type')

        print(f"\n Título: {titulo}")
        print(f" Data: {data_foto}")
        print(f"\n Explicação (Inglês):\n{explicacao[:200]}...")

        if tipo_media == "image":
            print(f"\n Imagem encontrada! Baixando...")
            salvar_imagem(url_media, titulo)
        elif tipo_media == "video":
            print(f"\n É um vídeo hoje! Assista aqui: {url_media}")

    except requests.exceptions.RequestException as e:
        print(f"Erro ao conectar com a NASA: {e}")


def salvar_imagem(url, titulo):
    """Baixa a imagem da URL e salva na pasta do projeto"""
    try:

        imagem_response = requests.get(url)

        nome_arquivo = f"{titulo.replace(' ', '_').replace(':', '')}.jpg"

        with open(nome_arquivo, 'wb') as f:
            f.write(imagem_response.content)

        print(f"Sucesso! Imagem salva como: {nome_arquivo}")

    except Exception as e:
        print(f"Não foi possível salvar a imagem: {e}")


if __name__ == "__main__":
    nasa_apod_viewer()
