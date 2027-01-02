# Estado y próximos pasos

Actualizado: 02/01/2027 (UTC). Leer al empezar un chat nuevo y actualizar al cerrar.

## Preferencias de Martín
- Hablarle en español rioplatense (argentino, con voseo).
- Mensajes breves y con cuadros.
- El repo es público y no le importa: subir todo directo. Afuera quedan solo claves y datos de socios.
- Antes de gastar plata o activar algo, pedirle el ok.

## Conexiones
- Entorno: ECOM E. Hosts habilitados: `api.kie.ai`, `api.apimart.ai`, `www.youtube.com`, `caixas-acusticas.vercel.app`.
- Claves probadas el 01/01/2027 (UTC), solo consultando saldo:
  - `KIE_API_KEY`: funciona, 244 créditos.
  - `APIMART_API_KEY`: reconocida, pero con saldo USD 0. Rechaza todo (error 402), incluso ver saldo y modelos, hasta cargar saldo.
- Ver saldo de Kie sin gastar: GET `https://api.kie.ai/api/v1/chat/credit` con `Authorization: Bearer`.
- ApiMart: base `https://api.apimart.ai/v1`, mismo tipo de autorización.
- Segundo cerebro: carpeta `SegundoCerebro` en su PC, solo lectura. Si se corta, pedir la carpeta de nuevo.
- Biblioteca de Anuncios: el conector de Meta (`ads_library_search`) funciona desde la nube, con la compu apagada (probado el 01/01/2027, Brasil). No devuelve el link de la landing y las landings están bloqueadas por la red.
- Búsqueda nocturna: Martín la quiere; falta programarla con su ok.
- Impultienda: falta conectarla.

## Plan de testeos (lo definió Martín)
- Primer testeo: en español, oferta de Brasil llevada a México.
- Segundo testeo: de un mercado latinoamericano a uno en inglés.
- Ruta de búsqueda: Brasil, después México a fondo; si en México ya está escalada, mirar Europa (Italia y otros).

## Próximos pasos
1. Cargar saldo en ApiMart (lo decide Martín) y volver a probar. Kie ya se puede usar.
2. **Elegida por Martín el 02/01/2027 para el primer testeo: planos de cajas de sonido en MDF, de Brasil a México** (ver `investigacion/oferta-cajas-de-sonido.md`). Verde (43 con más de 7 días). Landing y checkout vistos: TSL, R$ 19,90, Hotmart, 4 order bumps. Siguiente paso: definir producto, bonos, bumps y precio para México, y después la landing. **Plan B:** moldes de neceseres y bolsos (falta medirla bien). Van unas 65 frases desde la nube. Volver a medir el 09/01/2027. También quedan por ver las landings de Nerva Vita, Pilates con rosario, Clube do Idioma y Lucia Cimenes.
3. Procesar los archivos de Podio que pase. Volver a medir Estrela Guia: faltan 40 anuncios con más de 7 días.
4. Armar la carpeta de la oferta elegida en `Mis Ofertas`.
5. Rehacer la oferta de un socio para otro país cuando pase el link.
6. Probar ApiMart con una imagen y un clip de Omni Ext, con su ok. Por precio, ApiMart para Omni e imágenes y Kie para Veo. Requiere cargar saldo en ApiMart.

## Falta de las clases de Bilbao
- Reglas 1 y 5, cómo sigue "1 o 2 ofertas al...", y el funnel promedio en Latinoamérica.
