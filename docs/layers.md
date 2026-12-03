# Cómo funcionan las capas

![Cómo se llega a cada capa](img/layer-map.svg)

## Reglas

- **Todas las capas son momentáneas.** Mantienes la tecla de capa, usas la
  capa y, al soltar, vuelves a Base. No hay forma de quedarse "atrapado".
- **Hyper y Meh:** mantener `V` manda Hyper `✦` (`⌃⌥⇧⌘`) y mantener `R`
  manda Meh `◆` (`⌃⌥⇧`). Son combinaciones que ninguna app usa; quedan para
  Raycast y OmniWM. El mapa de atajos de la Mac vive en el repo `nix-config`:
  `docs/system/atajos.md`.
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
| Numbers | mantener `123` | pulgar izquierdo (`L_T1`) |
| Magic | mantener la varita, o `</>` + `123` | meñique izquierdo, o las dos manos |

## Capas

| Base | Programming |
|---|---|
| ![Base](../imgs_layers/Base.svg) | ![Programming](../imgs_layers/Programming.svg) |

| Numbers | NAV |
|---|---|
| ![Numbers](../imgs_layers/Numbers.svg) | ![NAV](../imgs_layers/NAV.svg) |

![Magic](../imgs_layers/Magic.svg)

## Activar con una mano, escribir con la otra

`123` se mantiene con el pulgar izquierdo (`L_T1`) y los números están en la
mano derecha, igual que NAV: pulgar izquierdo y flechas a la derecha. Antes
`123` estaba en el pulgar derecho, en la misma mano que los números; `R_T3`
quedó libre. `⌥` sigue en `S` y `L` al mantenerlas.

`docs/img/layer-map.svg` se dibuja a mano; no se regenera con `build.sh`. Si
cambia cómo se llega a las capas, actualízalo.
