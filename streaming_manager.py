from typing import Optional, Set
from streaming_service import Content, Film, TvShow

class StreamingException(Exception):
    pass

class StreamingManager:
    def __init__(self):
        self._media_content = {}
        self._insieme_contentui = set()
        self._tempo_totale = {}
        self._categorie = {}

    # --- R1: Film e TVShow ---
    def add_film(self, code: str, title: str, duration: int, views: int) -> None:
        self._media_content[code] = Film(code,title,duration,views)

    def add_tvshow(self, code: str, title: str, duration: int, views: int, episodes: int) -> None:
        self._media_content[code] = TvShow(code,title,duration,views,episodes)

    def get_content(self, code: str) -> Optional[Content]:
        return self._media_content[code]

    # --- R2: Riproduzione ---
    # Registra l’inizio della visione 
    def play(self, code: str) -> None:  # DA IMPARARE PER TENERE IL TEMPO
        self._insieme_contentui.add(code)

    def stop(self, code: str, minutes: int) -> None:
        if code not in self._insieme_contentui:
            raise StreamingException("Il contenuto non era in riproduzione.")
        contenuto = self._media_content[code]
        contenuto._views += 1
        self._insieme_contentui.remove(code)

    def is_available(self, code: str) -> bool:
        return code not in self._insieme_contentui

    def get_available(self, content_type: str) -> Set[str]:
        disponibili = set()
        for code, content in self._media_content.items():
            if content.get_type().lower() == content_type.lower() and code not in self._insieme_contentui:
                disponibili.add(code)
        return disponibili
        
    # --- R3: Categorie e relazioni ---
    def add_category(self, name: str) -> None:
        if name not in self._categorie:
            self._categorie[name ] = {} #dizionario vuoto come valore: _categorie = {"Action": {}}
        
    # qua dobbiamo creare un arelazione simmetrica 
    def connect_categories(self, name1: str, name2: str, level: int) -> None:
        if name1 in self._categorie and name2 in self._categorie:
            self._categorie[name1][name2] = level #metodo creazione relazione usando dizionari
            self._categorie[name2][name1] = level #simmetria

            #  _categorie = {"Action": {"Comedy": 5}, "Comedy": {"Action": 5}}

    def are_connected(self, name1: str, name2: str) -> bool:
        if name1 in self._categorie:
            if name2 in self._categorie[name1]: #se name2 è collegata a name1
                return True

    # deve resituire il livello di correlazione 
    def get_correlation(self, name1: str, name2: str) -> Optional[int]: 
        return self._categorie[name1][name2]

    def get_related(self, name: str) -> Set[str]:
        if name in self._categorie: #se name esiste
            self._categorie[name].keys() #prendo le chiavi del diionario dìcategorie
            
        return set(self._categorie[name].keys()) 
        
    # --- R4: Popolarità ---
    # popolarità_film = 100* speed* views * durata 
    def get_popularity(self, code: str, speed: int) -> float:
        if speed > 10:
            raise StreamingException("Speed troppo alto")

        # Prendo il contenuto dal dizionario dei contenuti
        contenuto = self._media_content.get(code)
        if contenuto is None:
            raise StreamingException(f"Contenuto {code} non trovato")

        # Tipo di contenuto
        tipo_contenuto = contenuto.get_type().strip().lower()  # rimuove spazi e mette minuscolo

        # Calcolo popolarità
        if tipo_contenuto == "film":
            popolarita = 100 * speed * contenuto.views * contenuto.duration
        elif tipo_contenuto == "tvshow":
            popolarita = contenuto.episodes + speed * contenuto.views
        else:
            raise StreamingException("Tipo contenuto non gestito")

        return float(popolarita)

        
            

    # --- R5: Percorso tra categorie ---
    # calcola la lunghezza minima del percorso 
    def get_path_length(self, start: str, end: str) -> Optional[int]:
        pass