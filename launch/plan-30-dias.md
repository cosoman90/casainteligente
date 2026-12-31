# Plan de Lanzamiento - 30 Días
## Desde Cero a Primeras Ventas (Modelo: Nichos Afiliados + Web Estática)

---

## RESUMEN EJECUTIVO

| Métrica | Objetivo Día 30 |
|---------|-----------------|
| **Web publicada** | ✅ Funcional, 10+ páginas core |
| **Contenido inicial** | 5 reviews profundas + 3 guías + 2 comparativas |
| **Suscriptores newsletter** | 50-100 |
| **Seguidores sociales** | TikTok: 500 | IG: 300 | YT: 100 |
| **Visitas web/semana** | 500-1000 |
| **Clics afiliados/semana** | 50-100 |
| **Primeras comisiones** | 1-3 ventas (validación) |
| **Automatizaciones activas** | 6/12 (ideas, guiones, calendar, precios, newsletter, backup) |

**Inversión**: 0 € (solo tiempo)
**Tiempo estimado**: 15-20h/semana (compatibilizable con trabajo)

---

## SEMANA 1: FUNDAMENTOS (Días 1-7)
### Objetivo: Infraestructura lista + 3 ideas validadas

#### Día 1 (Lunes) - Setup Técnico (3-4h)
- [ ] **Dominio**: Registrar `[tunicho].com` / `.es` (Namecheap, Porkbun, Cloudflare ~10€/año → *único gasto opcional, puedes usar subdominio Netlify gratis*)
- [ ] **Hosting**: Conectar repo GitHub a **Netlify** (gratis: 100GB BW, 300 min build/mes, forms, functions, edge)
- [ ] **Repo**: Crear `github.com/tuusuario/tunicho-web` (privado gratis)
- [ ] **Estructura web**: Copiar plantillas base (base.html, home.html, product-review.html, category.html, CSS, JS)
- [ ] **Deploy**: Primer deploy Netlify → URL temporal `tunicho.netlify.app`
- [ ] **DNS**: Configurar dominio personalizado en Netlify (si compraste dominio)
- [ ] **SSL**: Verificar certificado automático (Netlify lo hace solo)
- [ ] **Forms**: Activar Netlify Forms en formulario newsletter y contacto

#### Día 2 (Martes) - Configuración Analytics + Legal (2-3h)
- [ ] **GA4**: Crear propiedad → Measurement ID → Añadir a `base.html` (gtag.js)
- [ ] **Search Console**: Añadir propiedad → Verificar (HTML tag / DNS) → Enviar sitemap.xml
- [ ] **Sitemap**: Generar `sitemap.xml` estático (script en build) o Netlify plugin
- [ ] **Robots.txt**: Crear con reglas básicas (allow all, disallow /admin, /drafts)
- [ ] **Legal**: Adaptar y publicar 4 páginas legales (Aviso Legal, Privacidad, Cookies, Afiliados)
- [ ] **Cookie Banner**: Implementar script ligero consentimiento (localStorage + categorías)
- [ ] **Afiliados**: Crear cuenta **Amazon Associates ES** (requiere 3 ventas en 180 días para mantenerla activa)

#### Día 3 (Miércoles) - Branding + Páginas Core (3-4h)
- [ ] **Logo**: Crear en Canva (gratis) - versión SVG + PNG + favicon
- [ ] **Colores/Tipografía**: Definir en CSS variables (ya en style.css - personalizar)
- [ ] **Homepage**: Rellenar `home.html` con tus categorías reales + 3 productos estrella
- [ ] **Categorías**: Crear 4 páginas categoría (aspiradoras, airfryers, café, domótica) usando `category.html`
- [ ] **Sobre mí / Contacto**: Página simple con tu historia + formulario Netlify Forms
- [ ] **Menú navegación**: Verificar enlaces internos funcionan

#### Día 4 (Jueves) - Primeras Reviews (4-5h)
- [ ] **Seleccionar 3 productos estrella** (1 por categoría principal) - criterio: alta demanda, buena comisión, tú los conoces/puedes investigar bien
- [ ] **Investigar cada uno**: 30 min/producto (specs, reviews Amazon, YouTube, blogs, foros)
- [ ] **Rellenar plantilla `product-review.html`** con datos reales:
  - Datos técnico, pros/contras honestos, comparación 3 alternativas, veredicto, FAQ
  - **Imágenes**: Placeholder SVG por ahora (luego Canva o fotos reales)
  - **Enlaces afiliado**: Generar en Amazon Associates → Insertar con 🔗
- [ ] **Publicar**: Commit + push → Netlify deploy automático

#### Día 5 (Viernes) - Automatizaciones Base (3-4h)
- [ ] **Google Sheets Maestro**: Crear con pestañas: Ideas, Guiones, Calendar, Pipeline, Productos_Monitor, Dashboard, Tendencias, Respuestas_Tipo
- [ ] **Apps Script**: Proyecto vinculado a Sheet
- [ ] **Automatización 1**: Generación ideas (Gemini API via Apps Script + AI Studio key gratis)
- [ ] **Automatización 4**: Calendario editorial (movimiento automático de estados)
- [ ] **Automatización 10**: Backup GitHub Actions (workflow `.github/workflows/backup.yml`)
- [ ] **Telegram Bot**: Crear @BotFather → Token + Chat ID → Guardar en Apps Script Properties
- [ ] **Probar alertas**: Forzar error enlace / precio mínimo → Verificar notificación Telegram

#### Día 6 (Sábado) - Redes Sociales Setup (2-3h)
- [ ] **Cuentas**: Crear @tunicho en TikTok, Instagram, YouTube, Threads, X (mismo handle si posible)
- [ ] **Perfiles**: Foto/logo, bio optimizada ("Análisis honestos para tu casa 🏠 Link en bio 👇"), link en bio (Linktree gratis o página `/links` en tu web)
- [ ] **Buffer Free**: Conectar 3 canales (TikTok, Threads, X)
- [ ] **Meta Business Suite**: Conectar IG + FB
- [ ] **YouTube Studio**: Verificar canal para Shorts
- [ ] **Kit marca Canva**: Plantillas miniatura (9:16), Stories, Post cuadrado - colores/tipografía consistentes

#### Día 7 (Domingo) - Revisión + Plan Semana 2 (1-2h)
- [ ] **Check web**: Navegar todo, móvil + desktop, formularios, enlaces afiliado, legal
- [ ] **Search Console**: Inspeccionar URL home → Solicitar indexación
- [ ] **Analytics**: Verificar eventos page_view, scroll, click_affiliate
- [ ] **Lista tareas Semana 2**: Priorizar 3 reviews + 2 guías + 3 vídeos
- [ ] **Descanso real**: Desconectar mentalmente

---

## SEMANA 2: CONTENIDO + TRÁFICO INICIAL (Días 8-14)
### Objetivo: 8 piezas contenido público + 3 vídeos + 100 visits/semana

#### Día 8 (Lunes) - Generación Lote Contenido (3h)
- [ ] **Ejecutar Automatización 1**: Generar 10 ideas nuevas → Revisar → Mover 5 a "Calendar" (Lun-Vie)
- [ ] **Ejecutar Automatización 2**: Generar guiones para 3 vídeos (Lun, Mié, Vie)
- [ ] **Ejecutar Automatización 3**: Generar copy posts para 5 días (Lun-Vie)
- [ ] **Revisar y ajustar**: 15 min por pieza (tono, datos, CTA correcto)

#### Día 9 (Martes) - Review #2 + Vídeo #1 (4h)
- [ ] **Escribir Review #2** (categoría distinta a las 3 iniciales) - usar plantilla + datos reales
- [ ] **Grabar Vídeo #1** (guion generado ayer) - batch: grabar 3 seguidos si posible
  - Setup: Móvil + luz ventana + trípode 15€ / apilando libros
  - 3 tomas por escena → Editar en CapCut (plantilla guardada)
  - Subtítulos auto + corrección manual
  - Miniatura Canva + exportar 1080x1920
- [ ] **Publicar Review #2** + **Programar Vídeo #1** (TikTok 19h, Reels 20h, Shorts 18h)

#### Día 10 (Miércoles) - Guía Compra #1 + Vídeo #2 (4h)
- [ ] **Escribir Guía #1**: "Cómo elegir [categoría] en 2024" (plantilla guía: intro, criterios, top 3, FAQ, checklist)
- [ ] **Editar + Programar Vídeo #2** (grabado martes)
- [ ] **Publicar Guía #1** → Compartir en Threads/X + Stories IG
- [ ] **Newsletter #1**: Usar Automatización 7 → Revisar → Enviar (Brevo/MailerLite)

#### Día 11 (Jueves) - Review #3 + Comparativa #1 (3h)
- [ ] **Escribir Review #3** (tercera categoría principal)
- [ ] **Escribir Comparativa #1**: "Producto A vs Producto B: ¿Cuál comprar?" (plantilla comparativa)
- [ ] **Publicar ambos** → Enlazar cruzado (review ↔ comparativa)

#### Día 12 (Viernes) - Vídeo #3 + Oferta + Síntesis Semana (4h)
- [ ] **Editar + Programar Vídeo #3**
- [ ] **Buscar 1 oferta real** (Keepa / Amazon "Ofertas del día" / CamelCamelCamel) → Post "Oferta real" + Stories
- [ ] **Publicar Vídeo #3** (Viernes 19h - buen slot)
- [ ] **Responder TODOS comentarios** en web + redes (30 min)
- [ ] **Métricas semanales**: Automatización 8 (ejecutar) → Revisar dashboard → Anotar 3 insights

#### Día 13 (Sábado) - Contenido Evergreen + Link Building Ligero (3h)
- [ ] **Escribir 1 artículo evergreen** largo (2000+ palabras): "Guía definitiva [tema amplio]" → SEO on-page
- [ ] **Link building blanco**: 
  - Comentar en 5 blogs/foros relevantes (aportando valor, link en perfil/firma)
  - Responder 3 preguntas en Reddit r/Spain / r/AmazonES / foros especializados
  - Añadir web a directorios nicho (si existen, gratis)
- [ ] **Actualizar Sheet Pipeline**: Marcar publicados, mover siguientes

#### Día 14 (Domingo) - Descanso Activo + Plan Semana 3 (1h)
- [ ] **Revisar métricas**: Visitas, clics afiliado, suscriptores, engagement
- [ ] **Ajustar estrategia**: Qué funciona (temas, formatos, horarios) → Hacer más de eso
- [ ] **Plan Semana 3**: 2 reviews + 1 guía + 1 comparativa + 3 vídeos + 1 evergreen

---

## SEMANA 3: ESCALA + AUTOMATIZACIONES AVANZADAS (Días 15-21)
### Objetivo: 15 piezas contenido + 500 visits/semana + Automatizaciones 5,6,7,8,9 activas

#### Día 15 (Lunes) - Automatizaciones Completas (4h)
- [ ] **Automatización 5**: Documentar workflow programación (checklist viernes 30 min)
- [ ] **Automatización 6**: Monitoreo precios (Keepa API + Sheets) - configurar 20 ASINs top
- [ ] **Automatización 7**: Newsletter semanal (template + trigger viernes 10h)
- [ ] **Automatización 8**: Dashboard métricas (GA4 + GSC + Afiliados CSV + Social manual)
- [ ] **Automatización 9**: Tendencias (Google Trends RSS + Amazon Movers parse)
- [ ] **Probar todo el pipeline**: Idea → Guión → Grabación → Edición → Programación → Publicación → Métricas

#### Día 16 (Martes) - Review #4 + Vídeo #4 (4h)
- [ ] **Review #4** (nicho relacionado: ej. fregasuelos robot si hiciste aspiradoras)
- [ ] **Vídeo #4**: "Error común comprando [categoría]" (formato educativo, alta retención)
- [ ] **Publicar + Programar**

#### Día 17 (Miércoles) - Guía #2 + Comparativa #2 (3h)
- [ ] **Guía #2**: "Mantenimiento [producto] para durar años" (contenido evergreen, SEO largo plazo)
- [ ] **Comparativa #2**: "Top 3 [categoría] por menos de 200€" (alto intent comercial)
- [ ] **Publicar + Compartir**

#### Día 18 (Jueves) - Review #5 + Vídeo #5 (4h)
- [ ] **Review #5** (completa las 5 reviews core objetivo)
- [ ] **Vídeo #5**: "Mi setup [categoría] real en casa" (formato personal, confianza)
- [ ] **Publicar + Programar**

#### Día 19 (Viernes) - Evergreen SEO + Ofertas + Newsletter (3h)
- [ ] **Artículo Evergreen #2**: "Qué [producto] comprar según tu caso: 5 perfiles" (long-tail SEO)
- [ ] **Buscar 3 ofertas reales** → Programar posts ofertas (Vie, Sáb, Dom)
- [ ] **Newsletter #2** → Enviar
- [ ] **Métricas semanales** → Análisis profundo: Qué páginas convierten, qué keywords traen tráfico

#### Día 20 (Sábado) - Optimización Técnica + Link Building (3h)
- [ ] **Core Web Vitals**: PageSpeed Insights → Corregir (imágenes WebP, CSS crítico, JS defer)
- [ ] **SEO On-page audit**: Screaming Frog gratis (500 URLs) / Sitebulb trial → Títulos, H1, meta desc, alt, schema
- [ ] **Schema markup**: Añadir `Product`, `Review`, `Article`, `BreadcrumbList` JSON-LD en plantillas
- [ ] **Link building**: 5 comentarios valor + 3 respuestas Reddit/foros + 1 colaboración propuesta (guest post / intercambio)

#### Día 21 (Domingo) - Revisión Mes + Plan Semana 4 (2h)
- [ ] **KPIs Día 21**: Visitas, clics, comisiones (incluso 0), suscriptores, followers, contenido publicado
- [ ] **Identificar TOP 3**: Páginas con más tráfico, productos con más clics, vídeos con más views
- [ ] **Doblar apuesta**: Semana 4 = más de lo que funciona + 1 experimento nuevo
- [ ] **Plan Semana 4**: 2 reviews nicho largo + 1 mega-guía + 3 vídeos formato ganador + 1 test A/B

---

## SEMANA 4: CONVERSIÓN + PRIMERAS VENTAS (Días 22-30)
### Objetivo: Validar modelo (1-3 ventas) + Sistema sostenible

#### Día 22 (Lunes) - Review Nicho Largo #1 (3h)
- [ ] **Review específica**: Modelo concreto muy buscado (long-tail: "aspiradora robot pelo perro 2024")
- [ ] **Optimizar para conversión**: Tabla comparativa prominente, CTA arriba+abajo, veredicto claro
- [ ] **Publicar + Compartir en comunidades relevantes** (foros mascotas, grupos FB, Reddit)

#### Día 23 (Martes) - Mega-Guía Pilar (4h)
- [ ] **Guía definitiva 3000+ palabras**: "Todo sobre [categoría principal]: Guía 2024 completa"
- [ ] **Estructura**: Índice navegable, 5+ secciones, comparativas embebidas, FAQ 10+, checklist descargable (PDF Canva)
- [ ] **Lead magnet**: Checklist PDF a cambio de email (formulario Brevo embebido) → Automatización bienvenida
- [ ] **Publicar + Promocionar fuerte**: Newsletter dedicada, 3 hilos Threads, 5 Stories, 1 vídeo resumen

#### Día 24 (Miércoles) - Review Nicho Largo #2 + Vídeo #6 (4h)
- [ ] **Review #7**: Segundo long-tail alto intent
- [ ] **Vídeo #6**: Formato que MÁS funcionó en semanas 1-3 (replicar estructura, tema nuevo)
- [ ] **Publicar + Programar**

#### Día 25 (Jueves) - Optimización Conversión (3h)
- [ ] **Revisar top 5 páginas en Analytics**: ¿Dónde se cae la gente? (Hotjar/MS Clarity gratis - heatmaps)
- [ ] **A/B Test simple** (manual): Cambiar CTA texto/color en 1 página top → Medir 1 semana
- [ ] **Mejorar enlaces afiliado**: Verificar todos funcionan, añaden 🔗, `rel="nofollow sponsored"`
- [ ] **Añadir "Ver precio" flotante** (sticky bottom bar móvil) en reviews - CSS only

#### Día 26 (Viernes) - Vídeo #7 + Ofertas + Newsletter #3 (3h)
- [ ] **Vídeo #7**: "Actualización: Qué ha cambiado en [categoría] este mes" (formato recurrente)
- [ ] **Ofertas fin de semana**: 3 posts programados
- [ ] **Newsletter #3**: Enfoque "Lo mejor del mes" + mega-guía + ofertas
- [ ] **Métricas semanales** → Preparar informe Día 30

#### Día 27 (Sábado) - Link Building Escalado + Técnico (3h)
- [ ] **Guest post**: Escribir 1 artículo para blog aliado / medio nicho (gratis, por enlace + autoridad)
- [ ] **HARO / Periodistas**: Apuntarse a SourceBottle / Qwoted gratis → Responder 2 consultas relevantes
- [ ] **Broken link building**: Buscar enlaces rotos en blogs nicho (Check My Links extension) → Ofrecer tu contenido
- [ ] **Core Web Vitals check** → Verificar mejoras

#### Día 28 (Domingo) - Preparación Informe Final (2h)
- [ ] **Compilar datos**: Analytics, Search Console, Amazon Associates, Social, Newsletter, Web
- [ ] **Calcular**: Coste real (tiempo), Ingresos (comisiones confirmadas + pendientes), ROI tiempo
- [ ] **Identificar**: Qué 20% acciones trajeron 80% resultados

#### Día 29 (Lunes) - Día 30: Informe + Decisiones (3h)
- [ ] **Escribir informe 30 días** (plantilla abajo)
- [ ] **Decisión continuar/pivotar/escalar** basado en datos
- [ ] **Plan Mes 2** (si continuar): Objetivo 500€/mes → Qué escalar, qué automatizar, qué delegar

#### Día 30 (Martes) - CELEBRAR + Sistema (1h)
- [ ] **¡Has llegado al Día 30!** Reconocer el trabajo hecho
- [ ] **Sistema en marcha**: Automatizaciones corriendo, calendario lleno, proceso claro
- [ ] **Próximos pasos** claros en Sheet "Roadmap_Mes2"

---

## PLANTILLA INFORME DÍA 30

```
# INFORME 30 DÍAS - [NOMBRE PROYECTO]

## 1. RESUMEN EJECUTIVO
- Web publicada: [Fecha] | URL: [url]
- Inversión total: [0€ / X€ dominio] | Tiempo: [X horas totales]
- Estado: [Validado / En tracción / Pivotar]

## 2. KPIs PRINCIPALES
| Métrica | Objetivo | Real | % Cumplimiento |
|---------|----------|------|----------------|
| Páginas core publicadas | 10 | | |
| Reviews profundas | 5 | | |
| Guías/Comparativas | 5 | | |
| Vídeos publicados | 7 | | |
| Visitas web (semana 4) | 500 | | |
| Clics afiliados (semana 4) | 50 | | |
| Ventas confirmadas | 1-3 | | |
| Comisiones (confirmadas+pendientes) | >0€ | | |
| Suscriptores newsletter | 50 | | |
| Seguidores TikTok/IG/YT | 500/300/100 | | |

## 3. QUÉ FUNCIONÓ (TOP 3)
1. [Formato/Tema/Canal] → [Resultado] → Por qué crees que funcionó
2. 
3. 

## 4. QUÉ NO FUNCIONÓ (TOP 3)
1. [Acción] → [Resultado pobre] → Hipótesis + Próximo test
2. 
3. 

## 5. AUTOMATIZACIONES ACTIVAS (X/12)
✅ Funcionando: [Lista]
⚠️ Parciales: [Lista]
❌ Pendientes: [Lista]

## 6. CONTENIDO TOP PERFORMERS
| URL | Visitas | Clics Afiliado | Ventas | Ingresos Est. |
|-----|---------|----------------|--------|---------------|
| 1. | | | | |
| 2. | | | | |
| 3. | | | | |

## 7. CANALES TRÁFICO (Semana 4)
| Canal | Visitas | % Total | Calidad (rebote, tiempo) |
|-------|---------|---------|--------------------------|
| Orgánico (SEO) | | | |
| Directo | | | |
| Social (TikTok) | | | |
| Social (IG) | | | |
| Social (YT) | | | |
| Email | | | |
| Referral | | | |

## 8. PRODUCTOS ESTRELLA (Más clics/ventas)
1. [Producto] - [Clics] - [Ventas] - [Comisión est.]
2. 
3. 

## 9. DECISIÓN MES 2
☐ **ESCALAR** (Modelo validado) → Objetivo 500€/mes → Plan: [Resumen]
☐ **PIVOTAR** (Cambio nicho/formato) → Qué cambiar: [Detalle]
☐ **MANTENER** (Resultados lentos pero positivos) → Optimizar: [Detalle]
☐ **PARAR** (No viable) → Lecciones: [Lista]

## 10. PLAN ACCIÓN MES 2 (Primeras 2 semanas)
Semana 1: [3 acciones prioritarias]
Semana 2: [3 acciones prioritarias]
Automatizar: [Siguiente automatización]
Delegar: [Qué y a quién]
Presupuesto: [Si aplica]

## 11. LECCIONES CLAVE (Para memoria futura)
1. 
2. 
3. 
```

---

## CHECKLIST DIARIO (Copiar a Notion / Obsidian / Paper)

```
☐ Revisar alertas Telegram (precios, enlaces rotos)
☐ Responder comentarios web + redes (30 min)
☐ Revisar Calendar → Qué toca hoy (Grabar/Editar/Escribir/Programar)
☐ Ejecutar tarea principal del día (Bloque 3-4h sin distracciones)
☐ Publicar / Programar contenido
☐ Compartir en comunidades relevantes (5 min)
☐ Actualizar Sheet Pipeline (Estado → Publicado)
☐ Backup mental: ¿Qué aprendí hoy? (1 línea en Journal)
```

---

## HERRAMIENTAS GRATIS RESUMEN (Para tener a mano)

| Categoría | Herramienta | Uso |
|-----------|-------------|-----|
| **Web** | Netlify + GitHub | Hosting, CI/CD, Forms, Functions |
| **Analytics** | GA4 + Search Console | Tráfico, SEO |
| **Afiliados** | Amazon Associates ES | Comisiones |
| **Precios** | Keepa (free) + CamelCamelCamel | Histórico precios |
| **Keywords** | Google Trends + Search Console | Tendencias + Queries reales |
| **Automatización** | Google Sheets + Apps Script | Motor central |
| **IA** | Gemini (AI Studio) + Claude.web | Contenido |
| **Email** | Brevo (300/día) / MailerLite (1000/mes) | Newsletter |
| **Social** | Buffer Free + Meta Business Suite + YouTube Studio | Programación |
| **Diseño** | Canva Free | Miniaturas, PDFs, Logo |
| **Vídeo** | CapCut (móvil/PC) | Edición, subtítulos |
| **Alertas** | Telegram Bot | Notificaciones instantáneas |
| **SEO Audit** | Screaming Frog (500 URLs free) / PageSpeed | Técnico |
| **Heatmaps** | Microsoft Clarity (gratis ilimitado) | UX / Conversión |
| **Link Check** | Check My Links (extensión) | Broken link building |

---

## RECORDATORIOS MENTALES CLAVE

> **"Hecho es mejor que perfecto."** Publica, mide, mejora.
> **"La constancia vence a la intensidad."** 1h/día > 10h un domingo.
> **"El contenido evergreen es tu activo."** Las reviews y guías bien hechas generan tráfico años.
> **"La confianza es tu moneda."** Un enlace honesto vale más que 10 ventas forzadas.
> **"Automatiza lo repetitivo, humaniza lo importante."** IA para borradores, tú para juicio y voz.
> **"Los datos mandan, no el ego."** Si un formato no funciona tras 5 intentos, cámbialo.
> **"Disfruta el proceso."** Estás construyendo un activo que puede pagarte la libertad.

---

## PRÓXIMOS HITOS (Post Día 30)

| Hito | Objetivo | Señal de que estás listo |
|------|----------|--------------------------|
| **Mes 2** | 500€/mes | 3+ ventas/mes consistentes, 2000 visits/semana |
| **Mes 3-4** | 1000€/mes | 10+ ventas/mes, 5000 visits/semana, 500 suscriptores |
| **Mes 6** | 2000€/mes | 20+ ventas/mes, 10k visits/semana, 1500 suscriptores, 2-3 nichos |
| **Año 1** | 3000€+/mes | Sistema semi-autónomo, 50+ reviews, 30k visits/mes, equipo/colaboradores |

**Cada mes**: Repetir ciclo de 4 semanas (Contenido → Optimizar → Automatizar → Medir → Decidir).

---

**¡ÉXITO EN TU LANZAMIENTO!** 
Recuerda: El primer euro es el más difícil. El segundo ya sabe a libertad.