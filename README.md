# go60-keymap

El layout de mi MoErgo Go60, como código. Parte de
"Gentleman v3.3 35-keys" (exportado del Layout Editor) y de la plantilla
oficial [go60-zmk-config](https://github.com/moergo-keyboards/go60-zmk-config).
Desde aquí se edita el layout; el Layout Editor web ya no es la fuente de verdad.

## Archivos

- `config/go60.keymap`: capas, home row mods, macros y trackpads.
- `config/go60.conf`: opciones del firmware (por ejemplo, NKRO).
- `config/default.nix`: compila las dos mitades y las une en un solo `go60.uf2`.
- `imgs_layers/`: una imagen por capa (`Base.svg`, `NAV.svg`, ...) y
  `all-layers.svg`, generadas por `scripts/draw-layers.sh` con
  [keymap-drawer](https://github.com/caksoylar/keymap-drawer).

## Capas

![Capa Base](imgs_layers/Base.svg)

El resto, en [imgs_layers/](imgs_layers/). Cómo se conectan las capas
(tri-layer, teclas transparentes, qué capa manda), en [docs/layers.md](docs/layers.md).

## Compilar

La versión de ZMK está fijada al tag `v26.09` de
[moergo-sc/zmk](https://github.com/moergo-sc/zmk), en
`.github/workflows/build.yml` y en `build.sh`. Para cambiarla, cambia los dos
a la vez y, después de cargar el firmware, haz el factory reset de las dos
mitades.

- **GitHub Actions:** cada push compila; el `go60.uf2` queda en
  *Actions → Build → Artifacts*.
- **Local con Docker (Colima):** `./build.sh` deja `go60.uf2` en la carpeta
  y regenera las imágenes de `imgs_layers/`. Para regenerar solo las
  imágenes: `./scripts/draw-layers.sh`.

## Cargar el firmware

El mismo `go60.uf2` va en las dos mitades: primero la derecha, después la
izquierda. Paso a paso, y cómo hacer el reset de fábrica de las dos mitades,
en [docs/flashing.md](docs/flashing.md).

---

# Configuración personalizada de ZMK para el MoErgo Go60

![Logo de MoErgo](moergo_logo.png)

Este repositorio parte de la configuración oficial de ZMK para el MoErgo Go60,
el teclado partido inalámbrico. Sirve para desarrollar tu propio keymap y
compilar fácilmente tu propio firmware ZMK para el Go60.

**NOTA: también puedes personalizar el layout del Go60 con el Go60 Layout
Editor, una aplicación web. Para la mayoría de los usuarios es la opción
recomendada y más sencilla. Hay más información en el sitio oficial de soporte
del Go60 de MoErgo (ver recursos abajo).**

Estos pasos te permiten usar tu keymap en el teclado lo más rápido posible.
Usan GitHub Actions para compilar el firmware en línea.

Si quieres profundizar en ZMK y desarrollar funciones nuevas, se recomienda
instalar ZMK siguiendo la documentación oficial de ZMK (enlazada abajo).

## Recursos

- El sitio oficial de [soporte del Go60 de MoErgo](https://moergo.com/go60-support): documentación del Go60 y otros recursos técnicos.
- El [servidor oficial de Discord de MoErgo](https://moergo.com/discord): conversaciones al instante con otros usuarios del Go60.

- La [documentación oficial de ZMK](https://zmk.dev/docs): respuestas a muchas de tus preguntas sobre el firmware ZMK.
- El [servidor oficial de Discord de ZMK](https://discord.gg/8cfMkQksSB): conversaciones al instante con otros desarrolladores y usuarios de ZMK. ¡Un gran recurso técnico!

- La [distribución oficial de ZMK de MoErgo](https://github.com/moergo-sc/zmk): repositorio del firmware ZMK adaptado para el Go60 y el Glove80.

## Instrucciones

1. Inicia sesión en tu cuenta personal de GitHub, o créate una.
2. Crea tu propio repositorio usando este como plantilla
   ([instrucciones](https://docs.github.com/es/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template))
   y clónalo en tu computadora.
3. Edita los archivos del keymap según lo que necesites.
4. Haz commit y push de tus cambios a tu repositorio. Al hacer push, GitHub
   Actions empieza a compilar una versión nueva del firmware con el keymap
   actualizado.

## Archivos del firmware

Para encontrar el firmware y volver a cargarlo en el Go60:

1. Inicia sesión en GitHub y entra al repositorio de configuración al que
   acabas de subir los cambios del keymap.
2. Haz clic en "Actions" en la navegación principal y, en la navegación de la
   izquierda, en "Build".
3. Elige la ejecución que quieras en el centro de la página (según la fecha y
   hora de la compilación). Desde esta página también puedes lanzar una
   compilación nueva con el botón "Run workflow".
4. Al abrir la ejecución, abajo de la página aparece la sección "Artifacts".
   Ahí está el resultado de la compilación, en un archivo llamado `go60.uf2`.
5. Descarga `go60.uf2`.
6. Carga el firmware en el Go60 siguiendo [docs/flashing.md](docs/flashing.md)
   o la documentación del sitio oficial de soporte del Go60 (enlazado arriba).

Tu teclado ya está listo para usar.
