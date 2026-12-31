# Rediseñar una oferta para otro mercado (landing, imágenes y VSL)

Fuente: segundo cerebro de Bilbao, solo lectura, consultado el 31/12/2026. Leer el original en la PC antes de ejecutar:
`claude/skills/clonacion-integral/` (SKILL y references 02 y 03), `claude/memory/vsl-heygen-avatar-iii.md`, `claude/memory/heygen-api-billetera.md`, `claude/skills/avatarhype/SKILL.md`, `claude/skills/mini-novela/SKILL.md`, `claude/skills/edicion-limpia/SKILL.md`.

## Orden
1. Landing original en celular (390x844): mapa bloque por bloque, botones y precio.
2. Contexto del país: pronombre, jerga, moneda, instituciones, comparaciones de precio. El gancho (0 a 3 s) se reescribe como habla la gente, no se traduce literal.
3. HTML: misma estructura y orden. Precios con `{{price}}`, `{{original_price}}`, `{{savings}}`, `{{currency}}`.
4. Imágenes: sin texto se reusan; con texto se rehacen con IA (ApiMart, `gpt-image-2`). Primero un piloto.
5. Imágenes subidas a Impultienda: bloquea links de Shopify, postimg y similares.
6. VSL, checkout y OTO. Prueba en celular.

## VSL: motores y costos (los del segundo cerebro; verificar antes de gastar)
| Motor | Para qué | Costo |
|---|---|---|
| HeyGen Avatar III | VSL largos: misma cara y voz de punta a punta | No publica precio por minuto: medir con prueba corta. Avatar IV cuesta mucho más y sale por defecto si no se elige III |
| Veo 3.1 Fast (ApiMart) | Anuncios cortos y novelas, tomas de 8 s | Aprox. USD 0,13 por toma; novela de 3:30, USD 8 a 10 con reintentos |
| Omni (ApiMart) | Anuncios cortos con avatar | Aprox. USD 0,036 por segundo |
| wan2.7-r2v | Avatar con voz de referencia | Aprox. USD 0,06 por segundo |

- Regla del segundo cerebro: VSL con avatar por HeyGen; anuncios cortos por ApiMart. Omni y wan no mantienen estable cara y voz en videos largos.

## Cómo lo aplicamos nosotros
- Material propio o de socios. De otros vendedores se toma la estructura, no sus imágenes ni videos (Matías: modela, no descarga anuncios ajenos).
- Reseñas reales: se traducen, sin inventar nombres ni resultados.
- Claves de API: nunca en el repo ni en el chat.
