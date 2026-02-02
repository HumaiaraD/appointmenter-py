from abc import ABC, abstractmethod

class Appointments(ABC):
    @abstractmethod
    def schedule(self) -> str:
        pass

    @abstractmethod
    def cancel(self) -> str:
        pass

    @abstractmethod
    def reschedule(self, new_date) -> str:
        pass

    @abstractmethod
    def get_info(self) -> dict:
        pass    



