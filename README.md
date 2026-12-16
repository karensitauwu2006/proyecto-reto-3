# Web de KBYTE SL

Pagina web con tres apartados principales (`Inicio`, `Empresa` y `FAQ`), conectados mediante un menu de navegacion comun en la parte superior.

## Como funciona cada apartado

### 1. Inicio (`index.html`)
Es la pagina principal de la web. Contiene la barra de navegacion superior para moverse entre las secciones y la tarjeta de presentacion de `Proyecto 3`.

### 2. Empresa (`animation.html`)
Simula una linea de produccion mediante animaciones controladas por los botones `start` y `stop`:

- **Boton `start`:** inicia las animaciones, bloquea el propio boton para no lanzarlas dos veces seguidas y hace visible la animacion CSS.
- **Cinta principal (`#canvas`):** dibuja una cinta transportadora en movimiento por la que avanza un carrito. Al llegar a cada una de las dos estaciones, el carrito se detiene un momento mientras baja y sube un piston, y despues sigue hasta reiniciar el ciclo.
- **Segunda cinta (`#canvas2`):** muestra otra cinta con piezas rojas avanzando de forma continua y volviendo a entrar por la izquierda al llegar al final.
- **Animacion CSS (`.box` + `anim_xabi.css`):** bloque con tres circulos de colores y un suelo que esta oculto por defecto y se muestra mientras la simulacion esta activa.
- **Boton `stop`:** detiene las animaciones, vuelve a ocultar el bloque `.box` y reactiva el boton `start`.

### 3. Preguntas frecuentes y soporte (`faq.html` y `faq.js`)
Reune un apartado de dudas frecuentes y un formulario de contacto:

- **Preguntas frecuentes (`.faq`):** usa bloques desplegables (`<details>` y `<summary>`) para mostrar u ocultar la respuesta al pulsar sobre cada pregunta. Las primeras preguntas estan escritas en `faq.html`, y `faq.js` recorre un array con 25 preguntas y respuestas extra para generarlas y añadirlas automaticamente a la pagina.
- **Formulario de contacto (`.form`):** formulario (`Customer Support Form`) con campos obligatorios (nombre, apellidos, correo, pais, tipo de consulta, prioridad, asunto y descripcion) y botones para enviar (`Send`) o reiniciar los campos (`Reset`).

## Estilos (`styles.css` y `anim_xabi.css`)

- `styles.css`: controla el diseño comun de toda la web (menu superior, contenedores, desplegables del FAQ con signo `+` y `−`, formulario y adaptacion responsive para pantallas de hasta `600px`).
- `anim_xabi.css`: define los estilos de la animacion CSS usada en `animation.html`.

## Como abrir la web

Abrir el archivo `pagina/index.html` directamente en cualquier navegador o lanzarlo con Live Server desde VS Code.