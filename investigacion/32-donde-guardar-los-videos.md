# Investigación del video 32: dónde guardar los videos (leída el 28-dic-2026)

Todo lo de abajo lo leyeron subagentes en las páginas oficiales indicadas; los precios y las políticas cambian, así que en el video se dice «consultado el 28-dic-2026, compruébalo». Lo que no aparece, se marca «NO aparece».

## YouTube (público / no listado)
- Ayuda 157177: «Unlisted videos and playlists can be seen and shared by anyone with the link.» NO aparece nada sobre incrustar según la visibilidad. Ayuda 171780: la casilla «Allow embedding» es un ajuste aparte por video; sin Referer, error 153; «The YouTube API Terms of Service and Developer Policies apply to all access and use of the YouTube embedded player.»
- Políticas para desarrolladores (developers.google.com/youtube/terms/developer-policies), «F. User Experience > 3. Playback Integrity», texto literal: «1. API Clients must not charge users to watch content in an embedded YouTube player. 2. API Clients must not otherwise gate access to a video by requiring a user to take an action other than clicking the play button … if your API Client's normal functionality requires a certain action that is not specific to YouTube API Services, such as login or age verification, that functionality is allowed.»
- «API Client» = «a website or software application … developed by you that accesses or uses the YouTube API Services»; el IFrame Player API figura como servicio de la API. NO aparece si un muro de pago alrededor de la página cuenta como «cobrar por ver el reproductor» (es interpretación; no es asesoría legal).
- Guía de políticas: «You also cannot charge people a fee for services that are offered free of charge on YouTube.»
- NO aparece: límite de ancho de banda ni costo del reproductor incrustado.

## Bunny Stream (bunny.net/docs/stream/pricing, sin fecha en la página)
- Almacenamiento Frankfurt $0.01/GB (cada resolución codificada cuenta aparte). Entrega «Standard network»: Europa y Norteamérica $0.010/GB, Sudamérica $0.045/GB, Asia y Oceanía $0.030/GB, Oriente Medio y África $0.060/GB. Codificación estándar incluida. Mínimo «$1 minimum monthly usage». DRM aparte ($99/mes base).
- NO aparece en esa página: autenticación por token ni restricción por dominio/Referer (hay que leer otras páginas).

## Cloudflare Stream (developers.cloudflare.com/stream/pricing, modificada 2026-10-27)
- $5 al mes por cada 1,000 minutos de capacidad almacenada (prepago); $1 por cada 1,000 minutos entregados (pospago); ancho de banda incluido; entrada y codificación gratis; entrega redondeada a segmentos de 4 s. NO aparece mínimo ni plan incluido.
- Protección (…/viewing-videos/securing-your-stream/, modificada 2026-12-03): «By default, videos on Stream can be viewed by anyone with just a video id.»; `requireSignedURLs` bloquea los enlaces públicos; tokens con expiración (máx. 24 h); `allowedOrigins` limita los dominios. NO aparece si se basa en Referer u Origin.

## Vimeo (blog 28-oct-2026, actualizado 6-nov-2026; ayuda sin fecha)
- Planes individuales (facturados anualmente): Free $0, Creator $9/mes, Core $24.50/mes, Professional $71/mes. «Managed storage» (para videos no públicos o incrustables): 3 GB, 50 GB, 500 GB, 7 TB. Ayuda: «Embed domain-level privacy» NO está en Free ni Creator; sí en Core, Professional, Studio y Enterprise. Cuentas de uso empresarial no pueden usar los planes individuales (van a Studio, precio NO aparece). La página de precios no mostró cifras al leerla.

## Servidor propio (casa)
- Sin fuente externa: es aritmética con supuestos del creador (bitrate del video, alumnos, su subida a internet). NO se leyó ninguna tarifa de un hosting.
