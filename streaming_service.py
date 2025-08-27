from abc import ABC, abstractmethod

class StreamingException(Exception):
    pass

# qua abbiamo una classe astratta 
# rappresenta un contenuto multimediale
class Content(ABC):
    def __init__(self, code: str, title: str, duration: int, views: int):
        self._code= code
        self._title= title
        self._duration= duration 
        self._views= views


    @property
    def code(self) -> str:
        return self._code

    @property
    def title(self) -> str:
        return self._title

    @property
    def duration(self) -> int:
        return self._duration

    @property
    def views(self) -> int:
        return self._views
    
    @abstractmethod
    def get_type(self) -> str:
        pass

    def __repr__(self) -> str:
        return f"{self._code}, {self._title}, {self._duration}, {self._views}"


class Film(Content):
    def __init__(self, code, title, duration, views):
        super().__init__(code, title, duration, views)
    
    @property
    def code(self) -> str:
        return self._code

    @property
    def title(self) -> str:
        return self._title

    @property
    def duration(self) -> int:
        return self._duration

    @property
    def views(self) -> int:
        return self._views

    def get_type(self) -> str:
        return f" Film "
    
    
class TvShow(Content):
    def __init__(self, code, title, duration, views,episodes):
        super().__init__(code, title, duration, views)
        self._episodes = episodes
    
    @property
    def episodes(self):
        return self._episodes
    
    
    @property
    def code(self) -> str:
        return self._code

    @property
    def title(self) -> str:
        return self._title

    @property
    def duration(self) -> int:
        return self._duration

    @property
    def views(self) -> int:
        return self._views

    def get_type(self) -> str:
        return f" TvsShow "