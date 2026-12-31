# Cómo trabajamos las landings y las tiendas de socios

Fuente: Martín, 31/12/2026. Dice que Santiago Bilbao arma las landings de forma parecida.

## Landings
1. Martín pide la landing: oferta, país, idioma, precio y funnel de la winner.
2. Claude entrega el HTML partiendo de una copia de `plantillas/`, y las imágenes en archivos aparte, numeradas.
3. Martín sube las imágenes a Impultienda y pasa los links.
4. Claude pone esos links en el HTML.
5. Martín pega el HTML en Impultienda. Se revisa en el celular y se hace una compra de prueba.

## Imágenes y videos (cómo venía trabajando Martín en otros chats)
- Imágenes: **GPT Image 2 por Kie** (decidido por Martín; antes usaba GPT-4o Image). Nano Banana solo si Martín la pide.
- Videos: Veo 3. **Los clips los hace Martín** en su cuenta de Flow; Claude le pasa la foto y el prompt de cada uno.
- Voz: ElevenLabs, tiene plan pago. Idea de Martín: clip de Veo 3 + voz de ElevenLabs + sincronizar labios en Kie.
- Alternativa sugerida por Claude, sin probar: que Veo diga el guion y pasar ese audio por el cambiador de voz de ElevenLabs. Mantiene los tiempos, así que quizá no haga falta sincronizar.

## Carpeta de cada oferta en la compu de Martín
- Principal: `C:\Users\User\Desktop\Mis Ofertas`. Una carpeta nueva por oferta: `<producto>-<pais>`.
- Adentro: `1-landing` (HTML), `2-imagenes`, `3-ebook`, `4-anuncios` (textos, fotos y prompts para Flow), `5-videos` (clips que pone Martín) y `LEEME.txt` (qué va en cada lado y qué falta).
- Si la compu está apagada, armar todo en la nube y copiarlo cuando vuelva. Avisar qué quedó sin copiar.
- No usar `SegundoCerebro` ni `C:\Users\User\Ofertas` (herramientas de búsqueda de ofertas).

## Tiendas de socios
- Martín tiene socios que venden ebooks y están escalando. Los conoció en la mentoría de Matías Etchevers.
- Le pasan sus tiendas para que las remodele y las escale en otros países.
- De cada una, anotar: socio, país donde ya vende, funnel que usa y país destino.
- Mantener el mismo funnel y adaptar idioma, moneda y pasarela (`notas/pasarelas-por-pais.md`).
- Nombres, links y números de las tiendas de socios no van al repo mientras sea público.

## Crecer horizontal con una oferta de un socio (Martín, 31/12/2026)
- Misma oferta y mismo programa, con nombre nuevo y jerga del país destino.
- Todo separado de la original: marca, dominio, tienda, píxel, fanpage, checkout, scripts de seguimiento, links de imágenes, emails, textos legales y el PDF por dentro.
- Testimonios: Martín confirma que son del mismo programa y que tienen los derechos. Se traducen y se actualiza el nombre del programa. No se cambia lo que contó la persona ni sus resultados, y no se inventan reseñas.
- Antes de entregar, buscar en el HTML la marca, los links y los ID de la oferta original: no tiene que quedar ninguno.
