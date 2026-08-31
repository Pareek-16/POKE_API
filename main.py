import requests 

Base_Url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{Base_Url}/pokemon/{name}"
    response = requests.get(url)
    

    if response.status_code == 200:
       
        pokemon_data = response.json()
        return  (pokemon_data)
    else :
        print ("Failed to retrieve data. Please check the Pokémon name and try again.")

pokemon_name = input("Enter the name of the Pokémon: ")
pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    print (f"Name : {pokemon_info['name'].capalize()}")
    print (f"ID : {pokemon_info['id']}")
    print (f"Height: {pokemon_info['height']}")
    print (f"Weight: {pokemon_info['weight']}")