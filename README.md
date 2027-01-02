# Repunte

Aplicación web que muestra la altura del río, las próximas crecientes y bajantes, el viento y el tiempo en el Delta del Paraná (Caraguatá y canal Arias, río Luján y Circunvalación, y San Fernando).

© 2026 by Zuka

Dirección: https://repunte.ar/

## Cómo usarla

Abrir `index.html` en un navegador con internet. No necesita instalación ni servidor.

## De dónde salen los datos

- Altura del río y pronóstico en San Fernando: [INA, Alerta Hidrológico](https://alerta.ina.gob.ar/a5/secciones?seriesId=52)
- Viento, tiempo y temperatura estimada del agua: [Open-Meteo](https://open-meteo.com/)
- Avisos de tormenta a muy corto plazo: [SMN](https://www.smn.gob.ar/), licencia CC BY 4.0. Los copia `.github/workflows/avisos.yml` a la rama `datos`. En prueba: todavía no se muestran en el sitio.
- Contador de uso: [Abacus](https://abacus.jsn.cam). Cada dispositivo suma una vez por día, por semana y por mes, sin enviar datos personales.
- Luján y Circunvalación: datos de San Fernando corridos 30 minutos, según la comparación con las lecturas diarias de Tigre.
- Caraguatá y Arias: altura y pronóstico estimados a partir de San Fernando. El cálculo está en `herramientas/calibrar.py`. El sensor del arroyo Carapachay se muestra como referencia.
- Carapachay: lecturas del INA en el arroyo (serie 3279), en la escala de San Fernando. El pronóstico parte de la última lectura, se acerca de a poco al cálculo anterior y no baja más rápido de lo habitual en ese arroyo.
- Paraná de las Palmas y Canal Honda: lecturas del INA en el Paraná de las Palmas (serie 34851), en la escala de San Fernando. El pronóstico se calcula desde San Fernando y se ajusta con las últimas lecturas del sensor.

## Importante

No es un sitio oficial. Para navegar o ante una crecida, consultar los [avisos de Hidrografía Naval](https://www.hidro.gob.ar/oceanografia/pronostico.asp) y Defensa Civil (103).
