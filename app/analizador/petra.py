import math
import cmath

class Analizador_petra:
    def __init__(self, señal: list[float]):
        self.señal = señal
        self.N = len(señal)
        self.transformada: list[complex] | None = None

    def fft(self):
        """
        Calcula la FFT y devuelve:
        - frecuencias
        - valores complejos
        - magnitudes
        - fases
        """

        def _fft(x: list[complex]) -> list[complex]:
            n = len(x)
            if n <= 1:
                return x
            even = _fft(x[0::2])
            odd = _fft(x[1::2])
            T = [cmath.exp(-2j * math.pi * k / n) * odd[k] for k in range(n // 2)]
            return [even[k] + T[k] for k in range(n // 2)] + \
                   [even[k] - T[k] for k in range(n // 2)]

        # Convertimos la señal a complejos
        señal_c = [complex(x, 0) for x in self.señal]

        # FFT
        X = _fft(señal_c)
        self.transformada = X

        # Frecuencias (sin numpy)
        frecuencias = [(k / self.N) for k in range(self.N)]

        # Magnitudes y fases
        magnitudes = [abs(z) for z in X]
        fases = [cmath.phase(z) for z in X]

        return frecuencias, X, magnitudes, fases

    def abs_complejo_formula(z: complex) -> complex:
        a = z.real
        b = z.imag
        magnitud: float = math.sqrt(a*a + b*b)
        return complex(magnitud, 0)

    def fase(z: complex) -> float:
        return cmath.phase(z)

    def obtener_magnitudes(self) -> list[float]:
        if self.transformada is None:
            raise ValueError("Primero debes calcular la FFT.")
        return [abs(z) for z in self.transformada]

    def obtener_fases(self) -> list[float]:
        if self.transformada is None:
            raise ValueError("Primero debes calcular la FFT.")
        return [cmath.phase(z) for z in self.transformada]
