# Métricas del testeo y backend

Tiempos: vivo de Matías del 28/12/2026, ver `mentores/matias-etchevers/`. Lo marcado como "Claude" es interpretación o idea, no de un mentor.

## Decisión a las 24 horas
| Ventas | Qué hacer | Fuente |
|---|---|---|
| 0 | Apagar | Matías [0:43:15] |
| 1 o más | Otras 24 h, aunque pierda | Matías [0:43:15] |

- **Opinión de Martín:** si no hubo venta el primer día, la compra no fue lo bastante impulsiva (anuncios, landing, etc.). A validar con resultados. Matías respalda la base: es compra impulsiva y a las 24 h ya compran [1:34:23].
- **Excepción:** Matías también dice que, con presupuesto, se puede dejar 48 o 72 h [0:42:26].

**Dónde se cortó (Claude).** Matías mira costo por clic para la landing y agregados al carrito para la oferta [1:08:29]; no da valores de referencia.

| Qué pasó | Mirar primero |
|---|---|
| Pocos clics o clic caro | Anuncio |
| Clics sin agregados al carrito | Landing u oferta |
| Agregados sin compra | Checkout, precio o medios de pago |

## Píxel
- **Regla de Martín:** cada producto nuevo lleva un píxel nuevo. Lo respalda Matías: una oferta = un píxel, una fanpage y una tienda [1:42:44].

## CPA
- Matías no da un CPA esperado para testeos. Escalado: cerca de USD 20 con front de 20 [0:35:25]; en su winner, 16 con ticket de 40 [0:09:55].
- Comparar siempre el CPA con el ticket promedio: front + upsells + backend (Claude).
- Con USD 35 de gasto (cuenta): 1 venta = CPA 35; 2 = 17,5; 3 = 11,7.

## Partes de la oferta (Matías)
| Parte | Qué es | Precio |
|---|---|---|
| Front | El ebook que se anuncia; cubre el anuncio | Cerca de USD 20 [0:35:00] |
| Upsells | Extras en el checkout, mismo dolor más específico [1:32:19] | USD 2 a 5 [1:51:14] |
| Backend | 4 o 5 ofertas después de pagar, con video de 5 minutos [0:35:25, 0:35:53] | USD 80 o 50, con rebaja de hasta 50% si rechaza [0:35:53, 1:51:37] |

## Ideas de backend (Claude, no de Matías)
Matías no da ejemplos de productos de backend. Pregunta guía: **"ya compró esto, ¿qué va a necesitar o querer después?"**

| Tipo | Bajar de peso | Carpintería con sobrantes |
|---|---|---|
| Más rápido | Plan intensivo de 21 días | 10 proyectos de una tarde |
| Dárselo hecho | Menús y listas de compras de 3 meses | Planos y medidas listos para cortar |
| Curso en video | Clases de cocina o ejercicios | Paso a paso de cada mueble |
| El problema que sigue | Cómo no recuperar el peso | Cómo poner precio y vender |
| Pack completo | Todos los ebooks juntos | Todos los planos juntos |

Para ver backends reales: comprar una oferta escalada del nicho y anotar qué ofrece después de pagar.

## Upsells: qué dice el segundo cerebro (leído el 02/01/2027)
Solo la estructura. Los montos de ahí no se usan (pueden estar viejos).

| Momento | Qué se ofrece | Fuente |
|---|---|---|
| Antes de pagar (order bump) | Cero al lanzar; el checkout sale solo con el producto principal | `claude/memory/checkout-estandar-impultienda.md` |
| Si se va sin pagar | Oferta de salida con 25% de descuento | Misma |
| Después de pagar | Ofertas en cadena. Si rechaza, ruleta con 50% de descuento y pasa a la siguiente | `claude/memory/receta-funnel-tsl-postpago.md` |
| Dentro del área de miembros | 10 productos extra más premios | `claude/memory/receta-lanzar-oferta.md` |

- Su regla vigente para después del pago son 8 ofertas al mismo precio, cada una con 3 regalos. Todo lo prometido tiene que existir antes de prenderlo.
- Conectar cada rebaja con la oferta siguiente, acepte o rechace; si no, el embudo se corta (`funnel-postcompra-conectar-ds.md`).
- Botones claros ("Sí, quiero..."), nunca "Ver más": al tocar se cobra.
- Antes de inventar el backend, comprar el de la competencia y mirar qué ofrece (`decisiones-del-metodo.md`).
- Dice que sin backend activo ni medio de pago local, Europa y países caros pierden plata (`05-foso-competitivo-y-errores-caros.md`). Ahí también figura un ticket de 1,8 a 2,5 veces el front, sin datos que lo respalden a la vista.

**Contradicciones**
| Tema | Matías | Segundo cerebro |
|---|---|---|
| Extras en el checkout | Sí, USD 2 a 5 [1:51:14] | Cero al lanzar (memoria); una skill más vieja dice 1 a 3. Según `decisiones-del-metodo.md`, mandan las memorias |
| Ofertas después de pagar | 4 o 5 [0:35:25] | 8 (memoria); la skill dice 4, de más cara a más barata |

- **Propuesta para el testeo (Claude, falta ok de Martín):** 1 o 2 extras en el checkout como dice Matías y 1 oferta con rebaja después de pagar. Si vende, completar.
- **Sin confirmar:** la web de Impultienda anuncia upsells de un clic y cobro con Mercado Pago (https://impultienda.ar/), pero no se encontró si funcionan juntos. Probar con una compra o preguntar a soporte.
