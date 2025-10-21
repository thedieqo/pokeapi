import requests
from typing import Dict, List, Optional


class PokeGrafo:
    def __init__(self, url: str):
        self.url = url
        self.grafo: Dict[str, List[str]] = {}

    def obtener_datos(self) -> dict:
        respuesta = requests.get(self.url, timeout=15)
        respuesta.raise_for_status()
        return respuesta.json()

    def construir_grafo(
        self,
        nodo_actual: dict,
        grafo: Optional[Dict[str, List[str]]] = None
    ) -> Dict[str, List[str]]:
        if grafo is None:
            grafo = {}
        especie = nodo_actual["species"]["name"]
        evoluciones = [e["species"]["name"] for e in nodo_actual.get("evolves_to", [])]
        grafo[especie] = evoluciones
        for evolucion in nodo_actual.get("evolves_to", []):
            self.construir_grafo(evolucion, grafo)
        return grafo

    def inicializar(self) -> None:
        datos = self.obtener_datos()
        self.grafo = self.construir_grafo(datos["chain"])

    def mostrar_grafo(self) -> None:
        print("Grafo (Lista de Adyacencia):")
        for pokemon, evoluciones in self.grafo.items():
            print(f"  {pokemon} -> {evoluciones}")

    def obtener_nodos_ordenados(self) -> List[str]:
        return sorted(self.grafo.keys())


class BusquedaBinaria:
    @staticmethod
    def buscar(lista_ordenada: List[str], objetivo: str) -> bool:
        izquierda, derecha = 0, len(lista_ordenada) - 1
        while izquierda <= derecha:
            medio = (izquierda + derecha) // 2
            elemento_medio = lista_ordenada[medio]
            if elemento_medio == objetivo:
                return True
            elif elemento_medio < objetivo:
                izquierda = medio + 1
            else:
                derecha = medio - 1
        return False


def main() -> None:
    URL_EVOLUCION = "https://pokeapi.co/api/v2/evolution-chain/1/"
    grafo_pokemon = PokeGrafo(URL_EVOLUCION)
    grafo_pokemon.inicializar()
    grafo_pokemon.mostrar_grafo()
    nodos_ordenados = grafo_pokemon.obtener_nodos_ordenados()
    print("\nNodos ordenados:", nodos_ordenados)
    pruebas = ["ivysaur", "charmander"]
    print("\nResultados de búsqueda:")
    for nombre in pruebas:
        encontrado = BusquedaBinaria.buscar(nodos_ordenados, nombre)
        print(f"  ¿Existe '{nombre}'? -> {encontrado}")


if __name__ == "__main__":
    main()