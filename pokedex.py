import requests
from PIL import Image
from io import BytesIO
pokédex = []

def buscar_pokemon(nome):

    url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower()}"

    resposta = requests.get(url) 

    if resposta.status_code == 200:

        dados = resposta.json()
                                                                                        #Você precisa acessar as "camadas" dessa lista. Para pegar o primeiro tipo da lista, o caminho no código é:
                                                                                        #dados['types'][0]['type']['name']
                                                                                        #['types']: Entra na categoria de tipos.
                                                                                        #[0]: Pega o primeiro item da lista (em programação, a contagem começa no zero).
                                                                                        #['type']: Entra no dicionário do tipo.
                                                                                        #['name']: Pega finalmente o nome (ex: "electric").
        pokédex.append(print(f"--Tipo: {dados['types'][0]['type']['name']}"))               
        pokédex.append(print(f"\n--Nome: {dados['name'].capitalize()}"))
        pokédex.append(print(f"\n--ID: {dados['id']}"))
        (print(f"\n--Peso: {dados['weight']}"))
        (print(f"\n--Altura: {dados['height']}"))

        #Puxa a URL da imagem (sprite frontal padrão)
        url_imagem = dados['sprites']['front_default']
        
        if url_imagem:
            # Faz o download dos dados da imagem
            resposta_img = requests.get(url_imagem)
            #Transforma os dados em uma imagem que o Python entende
            img = Image.open(BytesIO(resposta_img.content))
            #Abre o visualizador de fotos do seu Windows
            img.show()




    else:
        print("Pokemon nao encontrado, tente escrever o nome do pokemon corretamento!")

pokemon = input("Digite o nome de um Pokémon: ")

buscar_pokemon(pokemon)