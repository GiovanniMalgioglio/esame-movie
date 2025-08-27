from streaming_manager import StreamingManager
from eccezione import StreamingException
from streaming_service import Content


def main():
    sm = StreamingManager()

    print("=== R1: Film e Serie TV ===")
    # aggiunta contenuti
    sm.add_film("F001", "Inception", 148, 1000)
    sm.add_tvshow("TV001", "Stranger Things", 50, 500, 8)

    # accesso contenuti
    film = sm.get_content("F001")
    tvshow = sm.get_content("TV001")
    print(film)    # F001,Inception,148,1000
    print(tvshow)  # TV001,Stranger Things,50,500


    print("\n=== R2: Riproduzione ===")
    # riproduzione
    sm.play("F001")
    try:
        sm.play("F001")  # dovrebbe lanciare eccezione
    except StreamingException as e:
        print("Errore atteso:", e)

    sm.stop("F001", 100)
    print("Visualizzazioni aggiornate:", sm.get_content("F001").views)  # 1001

    # contenuti disponibili
    print("Disponibili film:", ", ".join(sm.get_available("film")))   # F001
    print("Disponibili tvshow:", ", ".join(sm.get_available("tvshow")))   # TV001

    print("\n=== R3: Categorie e relazioni ===")
    sm.add_category("Drama")
    sm.add_category("Comedy")
    sm.add_category("Sci-Fi")

    sm.connect_categories("Drama", "Comedy", 5)
    sm.connect_categories("Drama", "Sci-Fi", 10)

    print("Drama collegato a Comedy?", sm.are_connected("Drama", "Comedy"))  # True
    print("Correlazione Drama-Sci-Fi:", sm.get_correlation("Drama", "Sci-Fi"))  # 10
    print("Categorie correlate a Drama:", sm.get_related("Drama"))  # {'Comedy','Sci-Fi'}

    print("\n=== R4: Popolarità ===")
    pop_film = sm.get_popularity("F001", speed=2)
    pop_tv = sm.get_popularity("TV001", speed=1)

    print("Popolarità Inception:", pop_film)
    print("Popolarità Stranger Things:", pop_tv)

    try:
        sm.get_popularity("F001", speed=11)  # eccezione prevista
    except StreamingException as e:
        print("Errore atteso per speed>10:", e)

#     print("\n=== R5: Percorso tra categorie ===")
#     path_len = sm.get_path_length("Comedy", "Sci-Fi")
#     print("Lunghezza percorso Comedy → Sci-Fi:", path_len)  # 2
# """
#     no_path = sm.get_path_length("Comedy", "NonExistent")
#     print("Lunghezza percorso verso categoria inesistente:", no_path)  # None



if __name__ == "__main__":
    main()
