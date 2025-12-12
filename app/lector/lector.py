from machine import ADC, Pin
import time

class Lector:
    def __init__(self, pin:int):
        """Inicializa el ADC en el pin indicado"""
        self.adc = ADC(Pin(pin))
       
    def tomar_lectura(self) -> float:
        """Lectura cruda (0–65535) convertida a voltaje (0–3.3 V)"""
        valor = self.adc.read_u16()
        voltaje = (valor / 65535) * 3.3
        return voltaje
    
    def muestrear(self, n:int, intervalo:float=0.1) -> list:
        """Toma n muestras con un intervalo en segundos"""
        muestras = []
        for _ in range(n):
            lectura = self.tomar_lectura()
            muestras.append(lectura)
            time.sleep(intervalo)
        return muestras
    
    def muestrear_freq(self, n:int, frecuencia:float=50.0) -> list:
        """
        Toma n muestras a una frecuencia dada (Hz).
        Ejemplo: frecuencia=50 → intervalo=0.02 s
        """
        intervalo = 1.0 / frecuencia
        muestras = []
        for _ in range(n):
            lectura = self.tomar_lectura()
            muestras.append(lectura)
            time.sleep(intervalo)
        return muestras


# -------------------------------
# Uso en un bucle infinito
# -------------------------------

lector = Lector(26)  # GP26 → ADC0

while True:
    # Bloque de muestreo (ejemplo: 128 muestras a 100 Hz)
    datos = lector.muestrear_freq(128, frecuencia=100)
    print(datos)

    # Pausa entre ciclos
    time.sleep(2)

        
        
    
    