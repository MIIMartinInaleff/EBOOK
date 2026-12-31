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
| Veo 3.1 Fast (ApiMart) | Anuncios cortos y novelas, tomas de 8 s | El segundo cerebro dice USD 0,13 por toma; **desactualizado**: la web de ApiMart hoy muestra cerca de USD 0,60 |
| Omni (ApiMart) | Anuncios cortos con avatar | Aprox. USD 0,036 por segundo |
| wan2.7-r2v | Avatar con voz de referencia | Aprox. USD 0,06 por segundo |

- Regla del segundo cerebro: VSL con avatar por HeyGen; anuncios cortos por ApiMart. Omni y wan no mantienen estable cara y voz en videos largos.

## Cómo lo aplicamos nosotros
- Material propio o de socios. De otros vendedores se toma la estructura, no sus imágenes ni videos (Matías: modela, no descarga anuncios ajenos).
- Reseñas reales: se traducen, sin inventar nombres ni resultados.
- Claves de API: nunca en el repo ni en el chat.

## Precios buscados en la web (31/12/2026, sin contar reintentos)
| Opción | Precio | 30 s | 5 min |
|---|---|---|---|
| HeyGen Avatar III, foto (API directa) | USD 0,99/min | 0,50 | 4,95 |
| HeyGen Avatar IV, foto (API directa) | USD 2,31/min | 1,16 | 11,55 |
| Veo 3.1 Fast en Kie | USD 0,30 cada 8 s | 1,20 | 11,40 |
| Kling AI Avatar en Kie | desde USD 0,0505/s | 1,52 | 15,15 |

- No se encontró HeyGen en Kie. Fuentes de HeyGen: blogs de terceros (lifeinside.io, sume.com, endless.app). Kie: kie.ai/pricing y kie.ai/v3-api-pricing. Confirmar en el panel antes de pagar.

### Kie contra ApiMart
| | Kie | ApiMart |
|---|---|---|
| Veo 3.1 Fast, 8 s | USD 0,30 | cerca de USD 0,60 |
| Omni, por segundo, 720p | USD 0,045 | USD 0,036 (segundo cerebro, sin confirmar) |
| GPT Image 2, por imagen | USD 0,03 | USD 0,0085 |

Fuentes: kie.ai/v3-api-pricing, kie.ai/gemini-omni, kie.ai/gpt-image-2, apimart.ai. (Sugerencia de arrancar con Kie: reemplazada por la captura de abajo.)

### ApiMart, captura de Martín (01/01/2027, página 1 de 3 de video)
1 crédito = USD 0,10. Imagen de baja calidad: confirmar los números. Pueden ser precios "desde", según resolución.

| Modelo | Créditos/s | USD/s | 30 s | 5 min |
|---|---|---|---|---|
| Grok Imagine 1.5 Ext | 0,102 | 0,0102 | 0,31 | 3,06 |
| Gemini Omni 1.2 Flash Ext | 0,16 | 0,016 | 0,48 | 4,80 |
| Kling V3 | 0,672 | 0,0672 | 2,02 | 20,16 |

- Omni sale cerca de un tercio que en Kie (USD 0,045/s; puede no ser la misma versión). Con esto conviene ApiMart para Omni e imágenes, y Kie para Veo.
- Falta ver: ficha de Omni Ext (resolución, segundos por clip, voz), Veo 3.1 e imágenes. No se ve HeyGen.

### Sincronizar labios en Kie (01/01/2027)
- Volcengine, video + audio: USD 0,04/s. 30 s = USD 1,20; 5 min = USD 12. Audio hasta 240 s (lite) o 210 s (basic), así que una VSL de 5 min va en dos partes. Si el video es más corto que el audio, lo repite.
- GPT-4o Image y GPT Image 2 cuestan lo mismo en Kie: USD 0,03 (1K).
- Fuentes: kie.ai/volcengine-video-to-video-lip-sync, kie.ai/4o-image-api, kie.ai/gpt-image-2.
