# Vanguard Athletics

Catálogo de la tienda. Sitio estático: puro HTML, CSS y JavaScript en un
archivo. No hay build, no hay dependencias, no hay servidor. Se abre
`index.html` en el navegador y funciona.

Los pedidos entran por WhatsApp con el mensaje ya armado (prenda, talla y
precio), para no andar preguntando "¿cuál querías?".

---

## Estructura

```
index.html          El sitio completo. Todo el catálogo vive al final, en JS.
img/                Fotos optimizadas (WebP 4:5). Lo único que se publica.
tools/
  optimizar.py      Recorta y comprime fotos nuevas.
  seleccion.html    Asignador visual: foto -> prenda.
netlify.toml        Config de deploy.
```

---

## Cambiar precios, tallas o prendas

Todo está en el bloque `const PRENDAS = [...]` al final de `index.html`.
Nada más ahí. No hay que tocar HTML ni CSS.

```js
{
  nombre: "Crop tee Breathe Anguish — Violeta",
  foto: "17.webp",        // archivo dentro de img/
  precio: 649,            // número pelón, sin $ ni comas
  antes: 799,             // precio tachado — borra la línea si no hay descuento
  tag: "Drop 01",         // etiqueta roja sobre la foto — opcional
  tallas: ["XS","S","M","L"],
  agotadas: ["XS"]        // salen tachadas y no se pueden elegir
}
```

Para quitar una prenda, borra su bloque. Para agregar una, copia otro y
cámbiale los datos. Cuida que cada bloque termine en coma menos el último.

### El número de WhatsApp

Arriba de `PRENDAS`, en `index.html`:

```js
const TELEFONO = "5214441234567";
```

Formato: `52` + `1` + los 10 dígitos. Sin espacios, guiones ni signos.

---

## Agregar las fotos de un drop nuevo

1. Mete los originales en `fotos-originales/` (esa carpeta no se sube al repo).
2. Corre:
   ```bash
   pip install pillow
   python3 tools/optimizar.py fotos-originales/ --prefijo drop02
   ```
   Salen en `img/` como `drop02-00.webp`, `drop02-01.webp`, etc.
3. Abre `tools/seleccion.html` en el navegador, asigna cada foto a su prenda
   y dale a copiar.
4. Actualiza los campos `foto:` en `PRENDAS` con los nombres que te dio.

**Pide los originales por Drive o AirDrop, no por WhatsApp.** WhatsApp las
baja a 720px y las comprime; de ahí ya no se recuperan. El script no las
agranda a propósito: estirar una foto chica solo infla el archivo e inventa
detalle que no existe.

---

## Publicar

Conecta el repo a [Netlify](https://netlify.com) (Add new site → Import from
GitHub). Detecta el `netlify.toml` y no le muevas a nada más. Cada `git push`
a `main` publica solo, en unos 20 segundos.

Para probar en local antes de subir:

```bash
python3 -m http.server 8000
# abre http://localhost:8000
```

Ábrelo así y no con doble clic: algunos navegadores bloquean cosas cuando el
archivo se abre directo desde el disco.

---

## Flujo de trabajo

Trabaja directo en `main`. Un solo dev y deploy instantáneo: las ramas y los
PRs no compran nada aquí y sí cuestan fricción.

La excepción: si vas a experimentar con un rediseño, haz una rama. Netlify
genera una URL de preview por rama automáticamente, y eso sirve para
enseñársela a José antes de publicar.

---

## Pendientes

- [ ] Número real de WhatsApp de José
- [ ] Precios reales (los actuales son de referencia)
- [ ] Mapeo correcto de fotos a prendas (`tools/seleccion.html`)
- [ ] `img/logo.png` — el logo dorado
- [ ] Usuario real de Instagram
- [ ] Dominio (~$200–400 MXN/año)
- [ ] Medidas reales de la guía de tallas — las de ahora son estándar, no medidas
      sobre las prendas
