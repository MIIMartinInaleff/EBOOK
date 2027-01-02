# Criterio de trabajo (Martín y Claude)

Lo que fuimos aprendiendo juntos. Cada punto dice de dónde sale. No reemplaza los criterios de Matías ni de Bilbao.
El segundo cerebro es material de otra persona, de solo lectura: acá van ideas resumidas, nunca precios. Leído el 02/01/2027.

## 1. Elegir una oferta (segundo cerebro)
| Nivel | Cómo se reconoce |
|---|---|
| Debajo de la base | No se recomienda. Se anota y se vuelve a medir |
| Base | Más de 40 activos con más de 7 días, de la misma oferta |
| Escalando | 40+ sostenidos 2 a 4 semanas, sumando anuncios nuevos |
| Whale | 80 a 100+ anuncios, o los mismos corriendo 45 a 90+ días |

- **La cuenta:** total menos los nuevos de la última semana = los de más de 7 días. Se mide por página, no por palabra.
- Si la misma oferta corre en varias páginas del mismo dueño, se suman.
- **Qué forma buscar:** sin cara, pago único bajo, landing de texto tipo ecom o quiz, garantía de 7 días, "para vos o para vender". Rubros: manualidades y belleza (costura, crochê, carpintería, papelería).
- **Qué evitar:** marcas personales, apps, suscripciones, venta por WhatsApp, IA, gastronomía y oficios (electricidad, mecánica).
- **Cuántos venden lo mismo:** 2 a 6 con gasto sostenido y ninguno domina, entrar; 7 o más, subnicho; 0 o 1, descartar.
- Si ya la venden en el país destino, se anota cuántos y desde cuándo. Es un dato, no descarta sola.

Fuentes: `claude/skills/cazar/SKILL.md`, `claude/memory/feedback-ofertas-a-modelar.md`.

## 2. Elegir qué anuncios modelar (segundo cerebro)
1. Copias activas de la misma pieza. 2. Días que lleva. 3. Puesto por impresiones.
- No modelar los que tienen menos de 100 impresiones ni los de una sola copia con menos de 7 días.
- Respetar la proporción de videos e imágenes del original.
- Modelar al original, no a un clon: el más viejo, con más piezas y que renueva cada semana.

Fuente: `claude/skills/clonacion-integral/references/01-caza-rayox-y-arbitraje.md`.

## 3. Backend (segundo cerebro)
Antes de inventarlo, mirar qué ofrece la competencia después de pagar. Fuente: `claude/memory/decisiones-del-metodo.md`.

## 4. Lo que aprendimos trabajando
- **Más de 7 días = probada. Menos de 7 = la siguen empujando.** La mejor tiene las dos cosas.
- **Las impresiones bajas no bajan la oferta**; sirven para elegir anuncios. Lo corrigió Martín y coincide con el segundo cerebro. Matías sí las usa para desconfiar de la oferta [1:15:15].
- **Vercel es alojamiento**, no donde se vende: el cobro puede ser por Hotmart u otro.
- **Order bump** va dentro del checkout, antes de pagar. **Upsell** va después.
- El conector no muestra impresiones ni landing: las capturas de Martín completan eso.
- **Mirar también los apagados en el país destino.** Cajas de sonido daba 0 activos en México, pero 3 páginas ya la habían probado y apagado. Sin activos no quiere decir virgen.
- **Separar lo estacional (Martín, 02/01/2027: "algunos productos son de temporada por Navidad, hay que tener cuidado"):** en fechas fuertes, medir aparte los anuncios de temporada.
  - Ejemplos vistos: pesebre a crochet (Katie McDow), +82 moldes de Navidad en madera (Maison Solutions), rutinas de vacaciones (Fernanda Oliveira).
  - Señales: la fecha en el título o los bonos (Adviento, velas de Navidad), y "regalo" o "llega a tiempo" en diciembre.
  - Una oferta que no es de Navidad también puede estar inflada por los regalos (libros de fieltro, crochet). Volver a medir después de Reyes, el 09/01.
  - Interpretación: guardar las estacionales buenas y prepararlas con tiempo para la próxima temporada. Las de la Biblia pueden tener otro empuje en Pascua (28/03/2027).
- **Cambiar el ángulo, no la oferta (Matías [1:33:08] y pedido de Martín):** buscar lo que ya funciona en cualquier nicho y preguntar si se puede girar a renta extra ("hacelo y vendelo"). Revisar si alguien ya usa ese ángulo en el destino. Ver `investigacion/busqueda-renta-extra.md`.
- **Contar por producto, no por página:** una página con 56 o 64 activos puede tener muchos productos de 4 anuncios (Babi Método OS, Solución Express).
- **Ver la landing antes de proponer un ángulo (02/01/2027):** Claude propuso "hacé y vendé" para los libros de fieltro sin haberla visto, y el modelo ya lo usaba. El título del anuncio no muestra el ángulo.
- **Muchos apagados y pocos activos viejos:** puede ser testeo fuerte o anuncios bajados. Anotarlo como riesgo, sobre todo en salud.
- **Al presentar una oferta, decir siempre la ruta:** dónde la vimos → a dónde la llevamos (pedido de Martín).
- **Muchos activos no es antigüedad (02/01/2027):** Missionária Flávia tiene 127 activos y 994 apagados, y relanza casi a diario. Mirar fechas antes que el total.
- **Pasar los 40 no alcanza:** Letícia Felisberto tiene 55 con más de 7 días, pero parece marca personal con curso y WhatsApp. Mirar qué vende y cómo.
- **Sumar páginas con el mismo texto:** los 150 moldes de bolsos se ven chicos por página y juntos llegan a unos 39 viejos. Que sean del mismo dueño es una inferencia.
- **Las frases de amor, oración y juegos traen novelas:** no usar esos totales para decir que un nicho está ocupado o libre.
- Un 0 en una frase no prueba que no haya competencia: probar varias, con las palabras de ese país.

## Checklist para cada búsqueda de producto
Seguirlo siempre que Martín pida buscar productos.
1. **Origen:** medir por página. Total menos los nuevos de la última semana, y que pase 40.
2. **Es una sola oferta:** separar los productos distintos y lo estacional.
3. **Destino, activos:** buscar también si el mismo dueño usa otra página para ese idioma (Saber Cristão en español, Christian Knowledge en inglés).
   Probar varias frases en el idioma del país. Quién la vende y desde cuándo.
4. **Destino, apagados:** quién la probó y dejó. Es una señal, no una prueba: puede haber fallado la ejecución.
5. **El vendedor original:** mirar si ya anuncia en el país destino, también en otro idioma.
6. **Landing y checkout:** Claude pasa el link de la Biblioteca y Martín trae la landing.
7. Recién ahí recomendar. Si falta un paso, decir "candidata", no "recomendada".

- **Error del 02/01/2027:** Claude dijo que nadie vendía La Biblia a crochet en EE. UU. y le faltaban los pasos 4 y 5.
- **El conector busca por texto** y devuelve página, título y fechas. No muestra imagen ni video: eso lo ve Martín en la Biblioteca.

### Página gratis con muchos anuncios (02/01/2027)
- Muchos anuncios a una página sin precio prueban que alguien paga por las visitas, no que la gente compre. Puede ser una fachada o juntar público.
- Antes de armar un producto propio desde ahí: buscar quién lo vende de verdad. Si no aparece nadie, testear chico. Es interpretación de Claude, no lo dijo un mentor.
- **Regla del segundo cerebro:** vender lo que otro regala solo es seguro si ese mismo producto ya tiene competidores vendiéndolo y escalando. "Si nadie lo vende, estás inventando." (`RAYO_X/casos/CASO_oposiciones_polaris.md`, lección 3)
- Por qué importa: si inventás y no vende, no sabés si falló el mercado o tu ejecución (`RAYO_X/doctrina/09_RAYO_X.md`).
- Abrir la landing también dentro del navegador de Facebook o Instagram (misma doctrina, 8.5): ahí cae casi todo el tráfico. No tiene nada sobre páginas de fachada.
- Mirar siempre si la oferta fuerte ya se copió en otros idiomas: el nervio vago pasaba el filtro en Argentina y estaba ocupado en 8 países más.

### Huecos en países chicos (02/01/2027, Biblioteca de Anuncios)
- Hueco, según Martín: un lugar donde la gente tiene el problema y nadie vende la solución.
- Señal buena: hay anuncios del problema (suplementos, clínicas, talleres) y ninguno del ebook.
- Tamaño del mercado (Martín, 02/01/2027): siempre es mejor un país con mucha población; los chicos igual sirven, como segunda opción. No lo respalda un mentor.
- Probar una sola palabra en el idioma local antes de decir que no hay nadie.
- Mirar páginas que lanzan en muchos idiomas chicos (Neuralforkids) para sacar ideas. Detalle en `investigacion/huecos-paises-chicos.md`.

## 5. Cómo trabajamos
1. Claude busca en Brasil con muchas frases de 2 o 3 palabras.
2. Cruza con México a fondo. Si ya está escalada ahí, mira Europa.
3. Claude pasa el link de la Biblioteca de Anuncios; Martín entra, saca la landing y se la pasa (lo ofreció el 02/01/2027). También capturas de anuncios y checkout, sin pagar ni dejar datos.
4. Claude lee todo, lo guarda y lo explica en un cuadro corto, en rioplatense.
5. Martín decide. Si una regla no le cierra, Claude la chequea en las fuentes y corrige.

## Contradicciones para tener presentes
| Tema | Una fuente | Otra |
|---|---|---|
| Impresiones bajas | Matías: desconfiar de la oferta | Segundo cerebro: no entra en el filtro |
| Vara | Matías: +50 y +10 días. Bilbao: +45/50 y +1/2 semanas | Segundo cerebro: +40 con más de 7 días |
| Cuándo apagar | Matías: a las 24 h sin ventas [0:43:15] | Segundo cerebro: no antes de gastar 2 a 3 veces el costo por compra |
| Oficios (electricidad, mecánica) | Hay ofertas activas en Brasil y México | Segundo cerebro: no modelarlos |
| Conector para medir antigüedad | `cazar`: sirve, con la cuenta de arriba | `RAYO_X/doctrina/09_RAYO_X.md`: no usarlo para eso |

## Checkout en Argentina
- Martín: en Argentina la gente ve euros y no compra; con Mercado Pago directo hay menos fricción.
- **Respaldado por el segundo cerebro:** Argentina siempre en tienda separada, en pesos y con Mercado Pago; nunca cobrar en dólares con tarjeta internacional (`clonacion-integral/references/01-caza-rayox-y-arbitraje.md` §5). "Un país sin su medio local no compra aunque tu checkout funcione" (`09_RAYO_X.md` §11.2).
- Otros países según esa misma tabla: Brasil con Pix; Polonia con BLIK; México y EE. UU. con Whop o Stripe. Los precios de ahí no se usan: pueden estar viejos.

## Abrir la landing antes de contar (02/01/2027)
Fuente: investigación propia en EE. UU., no de un mentor. Una familia de páginas de perros con 179 activos parecía vender guías por raza y vendía un producto físico. Confirmar primero que sea digital.
