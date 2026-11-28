# [NOMBRE DE LA RED]

Red de plataformas para ayudarse entre vecinos en los pueblos del Empordà, sin dinero de por medio.
La primera plataforma es la de **viajes**: un vecino que va hacia la estación, el médico u otro pueblo lleva a quien no tiene coche.

## Qué hay aquí

Web estática (HTML, CSS y JavaScript normal), lista para Vercel. **No usa inteligencia artificial** ni llama a ningún servidor.

| Página | Archivo |
|---|---|
| Inicio (pedir un viaje, ranking de pueblos) | `index.html` |
| Plataformas | `plataformas.html` |
| Puntos | `puntos.html` |
| Confianza y normas | `confianza.html` |
| Ayuda (embajadores, pedir llamada, vídeos) | `ayuda.html` |
| Ideas (proponer y votar) | `ideas.html` |
| Quiénes somos | `nosotros.html` |
| Contacto | `contacto.html` |
| Mi perfil (puntos, regalar, personas que ayudo) | `perfil.html` |

- `assets/styles.css`: diseño (paleta del Empordà, móvil primero, accesible).
- `assets/app.js`: menú, idioma, formularios, ideas, votos, regalos.
- `assets/textos.js`: todos los textos en castellano y catalán (generado).

## Cambiar textos

Los textos están en `herramientas/textos.py` (castellano y catalán). Después de cambiarlos:

```
python3 herramientas/generar.py
```

Esto vuelve a crear las páginas `.html` y `assets/textos.js`.

## Importante

De momento no hay base de datos: las ideas, los votos y los puntos se guardan solo en el navegador de cada persona.
Para que funcione entre vecinos de verdad hará falta un servidor con base de datos y cuentas.

Quedan por rellenar los datos entre corchetes: `[NOMBRE DE LA RED]`, fotos, nombres, email y cantidades de puntos.
