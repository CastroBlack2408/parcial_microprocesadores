# 1. Módulo Lector (Raspberry Pi Pico)
Este módulo se encarga de leer valores analógicos desde un pin ADC de la Raspberry Pi Pico. El funcionamiento es el siguiente:

Se inicializa el ADC en un pin específico.

Cada lectura devuelve un valor entre 0 y 65535.

Ese valor se convierte a voltaje entre 0 y 3.3 V.

El módulo permite tomar varias muestras, ya sea con un intervalo fijo o a una frecuencia determinada.

En resumen, este código es el encargado de capturar la señal real que luego será enviada al computador para su análisis.

# 2. Módulo Puertos
Este módulo detecta los puertos seriales disponibles en la computadora. Su función es simplemente listar los puertos COM para que el usuario pueda saber por cuál puerto está conectada la Raspberry o el dispositivo que envía los datos.

Es un módulo pequeño, pero necesario para identificar correctamente el puerto de comunicación.

# 3. Módulo Signalc
Este módulo se encarga de la comunicación serial entre la computadora y la Raspberry Pi Pico.

Su funcionamiento es:

Abre el puerto serial con un baudrate definido.

Lee líneas completas enviadas desde la Raspberry.

Si la línea tiene el formato [1.2, 3.4, 5.6], la convierte en una lista de valores flotantes.

Si la línea no tiene el formato esperado, devuelve una lista vacía.

En pocas palabras, este módulo recibe los datos que fueron muestreados en la Raspberry y los convierte en una lista de números lista para procesar.

# 4. Módulo Analizador_petra (FFT)
Este módulo realiza la Transformada Rápida de Fourier (FFT) utilizando el algoritmo recursivo de Cooley–Tukey.

Lo que hace es:

Convertir la señal en números complejos.

Aplicar la FFT recursiva.

Calcular:

las frecuencias,

los valores complejos,

las magnitudes,

y las fases.

Este módulo es el encargado de transformar la señal del tiempo al dominio de la frecuencia, lo cual permite analizar qué componentes frecuenciales contiene la señal.

# 5. Módulo TransformadaFourier (DFT)
Este módulo implementa la Transformada Discreta de Fourier (DFT) de forma directa.

A diferencia de la FFT, este método es más lento, pero sirve para:

Comparar resultados,

Entender mejor el proceso matemático,

O analizar señales pequeñas.

Este módulo no se usa directamente en el flujo principal, pero es útil como referencia teórica.

# 6. Módulo Grafycarlos
Este módulo se encarga de mostrar los resultados de la transformada de Fourier.

Incluye funciones para:

Imprimir el espectro de magnitud.

Imprimir el espectro de fase.

Imprimir los valores complejos.

Graficar:

magnitud,

fase,

plano complejo,

magnitud en decibelios.

En resumen, este módulo es el responsable de visualizar la información de manera clara y comprensible.

# 7. Funcionamiento general del sistema
El flujo completo del sistema es el siguiente:

La Raspberry Pi Pico toma muestras de una señal analógica usando el módulo Lector.

Esas muestras se envían por puerto serial a la computadora.

El módulo Signalc recibe los datos y los convierte en una lista de números.

El módulo Analizador_petra aplica la FFT para obtener el espectro de la señal.

El módulo Grafycarlos imprime y grafica los resultados.

El usuario puede ver:

las frecuencias presentes en la señal,

sus magnitudes,

sus fases,

y la representación en el plano complejo.