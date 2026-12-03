# Cómo funcionan las capas

![Cómo se llega a cada capa](img/layer-map.svg)

## Reglas

- **Todas las capas son momentáneas.** Mantienes la tecla de capa, usas la
  capa y, al soltar, vuelves a Base. No hay forma de quedarse "atrapado".
- **Las teclas de capa tienen fondo oscuro** en las imágenes de
  [imgs_layers/](../imgs_layers/).
- **Desde cualquier capa** siguen funcionando `⌫` (NAV), `</>`, `123` y el
  espacio: en Programming, Numbers y NAV esas posiciones son transparentes
  (`&trans`). Así puedes combinar capas, por ejemplo NAV + `123`.
- **Tri-layer:** mantener `</>` y `123` a la vez abre Magic (Bluetooth, RGB,
  bootloader) sin estirar el meñique a la esquina. En ZMK se llama
  `conditional_layers`.
- **Con dos capas activas**, en cada tecla manda la de número más alto:
  Magic (4) > NAV (3) > Numbers (2) > Programming (1) > Base (0). Por eso
  Magic va última: si no, las teclas `&none` de Programming la taparían.

## Cómo se llega a cada capa

| Capa | Tecla | Dedo |
|---|---|---|
| NAV | mantener `⌫` | pulgar izquierdo (`L_T3`) |
| Programming | mantener `</>` | fila de abajo derecha (`R_C3R5`) |
| Numbers | mantener `123` | pulgar derecho (`R_T3`) |
| Magic | mantener la varita, o `</>` + `123` | meñique izquierdo, o mano derecha |

## Capas

| Base | Programming |
|---|---|
| ![Base](../imgs_layers/Base.svg) | ![Programming](../imgs_layers/Programming.svg) |

| Numbers | NAV |
|---|---|
| ![Numbers](../imgs_layers/Numbers.svg) | ![NAV](../imgs_layers/NAV.svg) |

![Magic](../imgs_layers/Magic.svg)

## Pendiente: ¿con qué mano van los números?

Buena práctica: activar la capa con una mano y escribir con la otra. Hoy
`123` se mantiene con el pulgar derecho y los números también están a la
derecha. Hay dos opciones; ninguna está aplicada todavía.

**Opción A: `123` en el pulgar izquierdo** (`L_T1`, que hoy es `⌥`; ya tienes
`⌥` en `S` y `L`). Los números siguen a la derecha.

![Opción A](img/numbers-option-a.svg)

**Opción B: `123` queda en el pulgar derecho** y el teclado numérico pasa a la
mano izquierda; las F y los modificadores, a la derecha.

![Opción B](img/numbers-option-b.svg)

`docs/img/` se dibuja a mano (`layer-map.svg`) o una sola vez (las opciones);
no se regenera con `build.sh`. Si cambia cómo se llega a las capas, actualiza
`layer-map.svg`.
