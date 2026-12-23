# Propuesta de rediseño: Arte Funerario José Tuesta

- Generar: `python3 build.py` (escribe `index.html`). Publicar: subir `index.html`, `estilos.css`, `app.js`, `fonts/` e `img/`.
- Fotos opcionales en `img/`: `portada.jpg`, `lapidas.jpg`, `nichos.jpg`, `columbarios.jpg`, `sepulturas.jpg`, `inscripciones.jpg`, `limpieza.jpg`.
- Textos y datos tomados de la web actual (copias en caché, diciembre y septiembre de 2026). Los pasos de "Cómo trabajamos" y las preguntas frecuentes son redacción nueva: el cliente debe validarlos.

## Pendiente antes de publicar
- Validar teléfono, correo, dirección y textos con el cliente.
- Las páginas legales enlazan a las URL actuales (`/aviso-legal`, `/politica-de-privacidad`): si se sustituye el sitio, hay que conservarlas. Revisar el NIF y la política de cookies.
- Comprobar las URL antiguas (`/servicios`, `/contacto`) y redirigirlas.

## Fotografías
No se guardan en este repositorio (es público y muestran nombres de fallecidos). Coloque `portada.jpg`, las de cada servicio y `galeria-01.jpg`, `galeria-02.jpg`… en `img/` y ejecute `python3 build.py`. Antes de publicarlas, confirme que el cliente tiene permiso de las familias.
