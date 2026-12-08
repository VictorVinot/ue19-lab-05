import requests


def get_joke():
    url = "https://v2.jokeapi.dev/joke/Any?lang=fr&safe-mode"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("error"):
            print("Erreur renvoyée par l'API.")
            return

        print("=== Blague du jour ===")
        if data.get("type") == "single":
            print(data.get("joke"))
        elif data.get("type") == "twopart":
            print(data.get("setup"))
            print(f"-> {data.get('delivery')}")
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de la connexion à l'API : {e}")


if __name__ == "__main__":
    get_joke()