from flask import Flask, render_template, request
import requests

app = Flask(__name__)

POKEAPI_BASE_URL = "https://pokeapi.co/api/v2/"

@app.route('/')
def home():
    # Effectuer une requête pour obtenir la liste des Pokémon
    response = requests.get(POKEAPI_BASE_URL + 'pokemon')
    
    # Récupérer la liste des Pokémon et le nombre de Pokémon
    nbPokemons = response.json().get('count')
    tabPokemonsAPI = response.json().get('results', [])
    
    # Filtrage des Pokémon en fonction de la recherche
    search_term = request.args.get('search', '').lower()  # Récupère le terme de recherche
    if search_term:
        tabPokemonsAPI = [pokemon for pokemon in tabPokemonsAPI if search_term in pokemon['name'].lower()]
    
    return render_template('index.html', pokemons=tabPokemonsAPI, nbPokemons=nbPokemons)

@app.route('/pokemon/<int:id>')
def pokemon_detail(id):
    pokemon = get_pokemon_details(id)
    return render_template('detail.html', pokemon=pokemon)

def get_pokemon_details(id):
    response = requests.get(POKEAPI_BASE_URL + f'pokemon/{id}')
    return response.json()

@app.template_filter('extract_id')
def extract_id(url):
    return int(url.split('/')[-2])

@app.template_filter('getImg')
def getImg(id):
    response = requests.get(POKEAPI_BASE_URL + f'pokemon/{id}')
    return response.json().get("sprites").get("front_default")

if __name__ == '__main__':
    app.run(debug=True)
