from abc import ABC, abstractmethod
import random


# Basisklasse SmartDevice

class SmartDevice(ABC):
    
    def __init__(self, seriennummer: str):
        self._status = False
        self.__seriennummmer = seriennummer

    @property
    def seriennummer(self):
        return self.__seriennummmer
    
    def einschalten(self):
        self.status = True

    def ausschalten(self):
        self.status = False

    def get_status(self):
        return self._status
    
    @abstractmethod
    def reagiere_auf_notfall(self):
        pass

    @abstractmethod
    def simuliere_anwesenheit(self):
        pass


# Klasse Light

class Light(SmartDevice):
    def __init__(self, seriennummer: str):
        super().__init__(seriennummer)
        self._helligkeit = 0

    def set_helligkeit(self, wert: int):
        if 0<= wert <= 100:
            self._helligkeit = wert
        else:
            raise ValueError("Helligkeit muss zwischen 0 und 100 Prozent liegen!")
        
    def reagiere_auf_notfall(self):
        print(f"Licht {self.seriennummer}: Blinkt zur Warnung!")
        self.set_helligkeit(100)
        self.einschalten()

    def simuliere_anwesenheit(self):
        if random.choice([True, False]):
            self.einschalten()
            self.set_helligkeit(random.randint(30, 80))
        else:
            self.ausschalten()


# Klasse Thermostat

class Thermostat(SmartDevice):

    def __init__(self, seriennummer: str, temperatur: float = 20.0):
        super().__init__(seriennummer)
        self._temperatur = temperatur

    @property
    def temperatur(self):
        return self.temperatur
    
    @temperatur.setter
    def temperatur(self, wert: float):
        if 5 <= wert <= 30:
            self._temperatur = wert
        else:
            raise ValueError("Temperatur darf nur zwischen 5°C und 30°C liegen!")
        
    def reagiere_auf_notfall(self):
        print(f"Thermostat {self.seriennummer}: Heizung wird abgeschaltet!")
        self.temperatur = 5
        self.ausschalten()

    def simuliere_anwesenheit(self):
        neue_temperatur = random.uniform(18, 22)
        self.temperatur = neue_temperatur
        self.einschalten()


# Klasse Security-Sensor

class Security_Sensor(SmartDevice):
    def __init__(self, seriennummer):
        super().__init__(seriennummer)
        self._detected = False
        self._alarmsound = False

    def reagiere_auf_notfall(self):
        print(f"Sensor {self.seriennummer}: habe Stoerung erfasst!!!")
        self._detected = True
        self._alarmsound = True

    def simuliere_anwesenheit(self):
        self.detected = False
        self._alarmsound = False



    


# Hub
class Hub:
    def __init__(self):
        self._geraete: list[SmartDevice] = []

    def registriere_geraet(self, device: SmartDevice):
        self._geraete.append(device)

    def entferne_geraet(self, device: SmartDevice):
        self._geraete.remove(device)

    def anwesenheitssimulation(self):
        print("Starte Anwesenheitssimulation...")
        for geraet in self._geraete:
            geraet.simuliere_anwesenheit()

    def notfallmodus(self):
        print("!!!NOTFALLMODUS!!!")
        for geraet in self._geraete:
            geraet.reagiere_auf_notfall()


# Beispiel

if __name__ == "__main__":
    hub = Hub()

    lampe = Light("L-001")
    heizung = Thermostat("T-001")
    sensor = Security_Sensor("S-001")

    hub.registriere_geraet(lampe)
    hub.registriere_geraet(heizung)
    hub.registriere_geraet(sensor)

    hub.anwesenheitssimulation()
    hub.notfallmodus()

