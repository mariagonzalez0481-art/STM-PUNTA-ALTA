# Imágenes del sitio STM Punta Alta

Las fotos actuales son **marcadores provisorios** (archivos `.svg` que dicen "Foto pendiente").
Para reemplazarlas:

1. Prepará la foto en formato **WebP** (o JPG), horizontal, con la medida y el peso indicados.
2. Guardala en `sitio/img/` con el nombre indicado.
3. En el HTML, cambiá la extensión `.svg` por `.webp` (o `.jpg`) en el `src` de esa imagen.

Usá solo fotos propias del sindicato o con autorización expresa de su autor.
No uses fotos tomadas de medios periodísticos sin permiso.

| Archivo | Página | Qué foto va | Medida | Peso máx. |
|---|---|---|---|---|
| `sede-fachada.webp` | Institucional | Fachada actual de la sede, Juan José Paso 756/8 | 1200 × 900 px (4:3) | 200 KB |
| `consultorios.webp` | Beneficios (Salud) | Consultorio o enfermería, sin pacientes identificables | 1200 × 900 px (4:3) | 200 KB |
| `camping-pehuen-co.webp` | Beneficios (Camping) | Vista general del camping en Pehuen Co | 1200 × 900 px (4:3) | 200 KB |
| `sum-obra.webp` | Beneficios (SUM) | Avance de la obra del salón de usos múltiples | 1200 × 900 px (4:3) | 200 KB |

## Escudo

- `logo-stm.png` es el **escudo oficial**, tomado del archivo enviado por el sindicato (178 × 200 px).
  Se conservaron sus colores y proporciones; solo se hizo transparente el fondo blanco exterior al óvalo
  para que se vea bien sobre fondos celestes y azules.
- `sitio/favicon.png` (ícono de la pestaña) y `apple-touch-icon.png` (acceso directo en celulares) se generaron a partir del mismo escudo.
- **Conviene conseguir una versión de mayor resolución** (SVG, o PNG de al menos 600 px de alto):
  la actual es chica, y por eso en la página de inicio se muestra como máximo a su tamaño original.
  Al recibirla, reemplazá este archivo con el mismo nombre.

## Imagen para redes sociales

- `og-imagen.jpg` (1200 × 630 px) es la vista previa que aparece al compartir el sitio en Facebook o WhatsApp.
  Si cambia el logo, conviene regenerarla con el escudo oficial.
