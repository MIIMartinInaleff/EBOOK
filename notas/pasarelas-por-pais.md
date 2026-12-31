# Pasarela de pago por país

Fuente: segundo cerebro de Bilbao, `claude/skills/clonacion-integral/references/01-caza-rayox-y-arbitraje.md` (consultado el 31/12/2026).

| Vende en | Pasarela | Detalle |
|---|---|---|
| Argentina | Mercado Pago | Tienda aparte en ARS; no cobrar en USD con tarjeta internacional |
| México, EE.UU., Colombia, Chequia | Whop o Stripe | Precio local fijo con Impultienda Markets |
| España, Italia, Grecia, Países Bajos, Bélgica | Whop o Impul Pay | |
| Brasil | Impul Pay con Pix, o Whop | Evitar Stripe |
| Francia | Stripe + Carte Bancaire + Apple Pay | Evitar Whop |
| Polonia | Stripe + BLIK / Przelewy24 | Sin BLIK no convierte |
| Alemania, Austria, Suiza, nórdicos, Reino Unido, Rumania, Eslovaquia, Japón, Sudáfrica | Stripe | Whop prohibido en Suecia, Austria, Croacia y Turquía |

PayPal no figura en esa guía.

## Pendiente (Martín)
- Conectar Impultienda por MCP y usar el checkout de su tienda.
- Elegir primero oferta y país, y configurar una sola pasarela. Compra de prueba antes de pautar.
- Averiguar qué pide Whop para Argentina y cómo se retira la plata.
