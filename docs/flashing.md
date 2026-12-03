# Cargar el firmware y hacer el reset de fábrica

Cómo cargar `go60.uf2` en las dos mitades del Go60 y, después, dejar las dos
mitades con la configuración de fábrica para que se vuelvan a emparejar bien.

Fuente: documentación oficial de MoErgo, en inglés (diciembre de 2026):

- [Cargar un firmware ZMK nuevo en el Go60](https://docs.moergo.com/go60-user-guide/customizing-key-layout/#loading-new-zmk-firmware-onto-your-go60)
- [Reset de fábrica de la configuración y re-emparejamiento de las dos mitades](https://docs.moergo.com/go60-user-guide/troubleshooting/)
- [Preguntas frecuentes de solución de problemas](https://docs.moergo.com/go60-troubleshooting-faqs/)

## Cómo se nombran las teclas

MoErgo nombra las teclas por posición física (`T3` es una tecla de pulgar;
`C3R2` y `C3R3`, columna 3 de las filas 2 y 3), con un diagrama en la
[guía oficial](https://docs.moergo.com/go60-user-guide/customizing-key-layout/#putting-go60-into-bootloader-for-firmware-loading).
Estas combinaciones las lee el bootloader, no tu keymap, así que valen aunque
cambies el layout. Equivalencias con el layout de fábrica:

| Combinación | Izquierda (fábrica) | Derecha (fábrica) | En tu layout |
|---|---|---|---|
| `T3` + `C3R3` (bootloader) | `Ctrl + D` | `Alt + K` | pulgar `T3` + `D` / `K` |
| `T3` + `C3R2` (reset de fábrica) | `Ctrl + E` | `Alt + I` | pulgar `T3` + `E` / `I` |

Las letras coinciden con tu layout porque es QWERTY; el pulgar `T3` es la
tecla que en el layout de fábrica es `Ctrl` (izquierda) o `Alt` (derecha).
Si dudas cuál es, míralo en el diagrama.

## Antes de empezar

- El archivo `go60.uf2` viene de `./build.sh` (queda en la raíz del repo) o de
  GitHub: *Actions → Build →* la ejecución que quieras *→ Artifacts*. GitHub
  lo baja dentro de un zip; descomprímelo.
- Si el nombre del archivo es largo, macOS falla al copiarlo (error -43).
  Déjalo como `go60.uf2`.
- Usa el cable blanco del Go60, conectado directo a la Mac, sin hub.
- Ten a mano el teclado de la Mac por si algo falla.

## 1. Cargar el firmware (primero la derecha, después la izquierda)

El **mismo** `go60.uf2` va en las dos mitades. Si cada mitad queda con una
versión distinta, dejan de comunicarse.

### Mitad derecha

1. Apaga la mitad derecha con su interruptor.
2. Conecta el cable USB de la Mac a la mitad derecha.
3. Mantén apretadas `T3` + `C3R3` de la mitad derecha. (alt + k)
4. Sin soltarlas, prende la mitad derecha.
5. Comprueba que esté en modo bootloader: el LED rojo junto al interruptor
   late despacio y en el Finder aparece la unidad `GO60RHBOOT`.
   - Si el LED parpadea rápido, está en bootloader pero sin conexión USB:
     revisa el cable.
   - Si el LED queda fijo o apagado, no entró: repite desde el paso 1.
6. Copia `go60.uf2` en `GO60RHBOOT`. Cuando termina, la unidad desaparece
   sola.

### Mitad izquierda

7. Pasa el cable a la mitad izquierda.
8. Apágala, mantén `T3` + `C3R3` de la mitad izquierda y préndela sin
   soltarlas. (crtl + d)
9. Comprueba que el LED rojo lata despacio y que aparezca `GO60LHBOOT`.
10. Copia `go60.uf2` en `GO60LHBOOT`. La unidad desaparece sola.

Si macOS dice que la copia falló pero la unidad desapareció, la copia
funcionó: el teclado se reinicia antes de que macOS reciba la confirmación.

Para salir del bootloader sin cargar nada, apaga y prende esa mitad.

### Atajo desde el teclado

Si el teclado ya funciona y las dos mitades tienen el mismo firmware, puedes
entrar al bootloader sin apagar nada:

- **Izquierda:** `Magic + Tab`.
- **Derecha:** `Magic` + la última tecla de la fila de arriba a la derecha.

`Magic` es la tecla de arriba a la izquierda. Si el atajo no responde, usa el
método del interruptor, que funciona siempre.

## ¿Hace falta cargar las dos mitades?

No siempre. La mitad izquierda es el "cerebro" (la *central*, en términos de
ZMK): ahí corren el keymap, las capas, los hold-tap, las macros y el
procesamiento de **los dos** touchpads (sensibilidad, scroll, inversiones). La
mitad derecha solo le manda a la izquierda qué tecla se apretó y cómo se
mueve su touchpad.

**Basta con cargar la izquierda** cuando, desde la última vez que cargaste las
dos mitades, el único archivo que cambió es `config/go60.keymap`. Eso cubre
capas, teclas, macros, hold-tap y los `input-processors` de los touchpads.

**Carga las dos** si cambió cualquiera de estas cosas:

- La versión de ZMK (`v26.09` en `build.sh` y en
  `.github/workflows/build.yml`). Es el "firmware update" del que habla
  MoErgo. Después, haz también el reset de fábrica de las dos mitades.
- `config/go60.conf` (las "advanced configuration" del Layout Editor).
- `config/default.nix`, el `Dockerfile` o cualquier cosa que no sea el keymap.

Para estar seguro, mira qué archivos cambiaron desde el commit que cargaste en
las dos mitades:

```bash
git diff --name-only <commit-cargado-en-ambas> HEAD
```

Si la única línea es `config/go60.keymap` (y, si quieres, `imgs_layers/`,
`docs/` o `README.md`, que no van al teclado), alcanza con la izquierda. Si
aparece cualquier otro archivo, carga las dos.

Para cargar solo la izquierda, con el teclado funcionando: conecta el cable a
la izquierda, `Magic + Tab`, copia `go60.uf2` en `GO60LHBOOT` y listo. Si la
derecha deja de escribir después, carga también la derecha.

Fuentes: [Split Keyboards](https://zmk.dev/docs/features/split-keyboards)
y [Pointing Devices](https://zmk.dev/docs/hardware-integration/pointing) en
la documentación de ZMK.

## 2. Reset de fábrica de las dos mitades

MoErgo recomienda hacerlo después de cada cambio de versión de ZMK. Si solo
cambias el keymap con la misma versión de ZMK, no hace falta. Aun así, sirve
como primer arreglo si, después de cargar el firmware, una mitad no escribe,
el USB se porta raro o algo queda inconsistente.

**Qué borra:** los perfiles Bluetooth, el emparejamiento entre las dos
mitades, el RGB y las demás preferencias guardadas.

**Qué no borra:** el firmware. El layout sigue siendo el que cargaste.

Hazlo siempre en **las dos mitades**: el emparejamiento entre ellas está
guardado en cada una, así que si reseteas solo una, dejan de reconocerse.

### Mitad izquierda

1. Apaga **las dos** mitades.
2. Mantén `T3` + `C3R2 (Ctrl + E)` de la mitad izquierda.
3. Sin soltarlas, prende la mitad izquierda.
4. Espera 5 segundos con las dos teclas apretadas.
5. Apaga la mitad izquierda.

### Mitad derecha

6. Con las dos mitades apagadas, mantén `T3` + `C3R2 (Alt + I)` de la mitad derecha.
7. Sin soltarlas, prende la mitad derecha.
8. Espera 5 segundos con las dos teclas apretadas.
9. Apaga la mitad derecha.

### Volver a emparejar las dos mitades

10. Prende las dos mitades **al mismo tiempo**.
11. Prende el RGB con `Magic + T` y comprueba que se encienda en las dos
    mitades. Si una mitad no se enciende, conéctala a la corriente por USB y
    vuelve a probar: puede ser batería baja.
12. Apaga el RGB con `Magic + T`.
13. Espera al menos **un minuto** sin apagar nada, para que la configuración
    nueva quede guardada.

### Volver a conectar con la Mac

El reset borra los perfiles Bluetooth. Si usas el Go60 por Bluetooth:

1. En la Mac, en *Ajustes del Sistema → Bluetooth*, olvida el dispositivo
   Go60.
2. En el teclado, elige un perfil Bluetooth con `Magic + X`, `C`, `V` o `B`
   (perfiles 0 a 3 de tu capa Magic). Después del reset están todos vacíos.
3. Empareja el Go60 desde la Mac.

Por cable no hace falta emparejar: si no escribe, elige la salida USB con
`Magic` + el pulgar izquierdo que en tu capa Base es el clic del medio
(`MB3`).

## Resumen del orden completo

1. Cargar `go60.uf2` en la derecha (sáltatelo si solo cambió el keymap; ver
   "¿Hace falta cargar las dos mitades?").
2. Cargar `go60.uf2` en la izquierda.
3. Si cambió la versión de ZMK (o algo falla): reset de fábrica de la
   izquierda, después de la derecha, y volver a emparejar las dos mitades.
4. Si usas Bluetooth y hiciste el reset: volver a emparejar con la Mac.
