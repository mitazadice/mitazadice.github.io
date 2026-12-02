# Mi Taza Dice — catálogo

Página: https://mitazadice.github.io

## Cómo funciona

- Cada **carpeta dentro de `img/`** es un **estilo** (Rudas, Tiernas, …) y aparece como filtro.
- Cada **foto** dentro de la carpeta es **una taza**. El nombre sale del archivo:
  `PikachuImpact.jpg` → "Pikachu Impact".
- Al subir cambios a GitHub, una acción automática (`.github/workflows/publicar.yml`) arma el
  catálogo y publica la página en 1–2 minutos.

## Agregar un estilo nuevo (desde la web de GitHub)

1. Abre el repositorio → carpeta `img` → **Add file → Upload files**.
2. Arrastra la carpeta completa con sus fotos (por ejemplo `Navidad/`) y da **Commit changes**.
3. Espera 1–2 minutos y recarga la página.

Para quitar una taza, borra su foto; para quitar un estilo, borra su carpeta.

## Precio y descripción por estilo (opcional)

Crea `img/<Estilo>/info.txt` con:

```
descripcion: Diseños de acción a todo color
precio: 180
capacidad: 325 ml
```

## Otros ajustes

`config.js`: título, subtítulo y número de WhatsApp para el botón "Pedir".

## Ver la página en tu computadora

```
python generar.py
python -m http.server 8765
```

y abre http://localhost:8765
