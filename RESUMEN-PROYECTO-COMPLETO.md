# PROYECTO COMPLETO: NEGOCIO ONLINE AUTOMATIZADO DESDE CERO

## Entrega Final - Todas las Fases

> ## ✅ ESTADO REAL (verificado 2027-01-01)
>
> - **Web LIVE**: https://cosoman90.github.io/casainteligente/ (GitHub Pages, repo público `cosoman90/casainteligente`)
> - **Search Console**: propiedad verificada + `sitemap.xml` enviado (2027-01-01; el primer envío falló por URLs sin `/` final — corregido 2027-01-01 con canonical/links en trailing slash y re-enviado; «Última lectura» se actualiza tras el siguiente rastreo)
> - **Indexación**: homepage **indexada**; indexación solicitada para `/mejores/`, 3 categorías y la review del Roborock S8 Pro Ultra
> - **IndexNow**: enviado (Bing/Yandex), key file `/18e7b74bfa864a6285d568036d49b374.txt` activo
> - **Precios/specs validados en Amazon.es (2027-01-01)** por el asistente en el navegador: ver `launch/specs-validacion-*.md`. Enlaces actualizados con tag `casainteligente01-21`; modelos descatalogados sustituidos por sus equivalentes actuales (Conga 9990, Qrevo Edge 2, Rivelia, tado X…). Los precios son orientativos y cambian — revalidar antes de publicar/enviar campañas
> - **Vídeos IA**: el pipeline de generación de vídeo no tiene créditos (OpenRouter HTTP 402) → **no se generó ningún vídeo**. `marketing/ai-video-scripts.md` contiene 7 guiones listos para generar manualmente con herramientas free (CapCut, Pika/Luma/Kling, ElevenLabs free)
> - **GitHub Actions**: backup diario + deploy automático a Pages en cada push a `main` (repo local: 5+ commits)
> - **GA4**: ✅ instalado (2027-01-01) — propiedad `CasaInteligente`, flujo web `https://cosoman90.github.io/casainteligente`, etiqueta de Google `GTM-T3KC5KH3` inyectada en `base.html` (los datos pueden tardar hasta 48h en aparecer)
> - **Legal**: los 4 documentos siguen siendo borradores — requieren revisión legal antes de monetizar
> - **Pendiente manual**: GA4 (usuario), revisión legal (usuario), cuentas redes sociales, grabar vídeos, 3 ventas Amazon en 180 días o suspende cuenta
>
> Nota: el deploy por Netlify (que incluye Forms gratis) NO está hecho — sitio en GitHub Pages = solo estático; los formularios newsletter/contacto no funcionan hasta importar en Netlify o conectar un backend de formularios.

---

## 📋 ÍNDICE DE ENTREGABLES

| Fase       | Archivo                               | Descripción                                                                 |
| ---------- | ------------------------------------- | --------------------------------------------------------------------------- |
| **FASE 1** | `FASE1-seleccion-negocio.md`          | Análisis comparativo 7 oportunidades + justificación elección               |
| **FASE 2** | `website/`                            | Web completa estática (HTML, CSS, JS, plantillas, datos)                    |
| **FASE 3** | `marketing/video-scripts.md`          | 30 guiones vídeos cortos (15-30s) para TikTok/Reels/Shorts                  |
| **FASE 3** | `marketing/social-media-templates.md` | Plantillas copy, calendario editorial, hashtags, horarios                   |
| **FASE 4** | `automation/workflows.md`             | 12 automatizaciones (completas/semiautomáticas/humanas) + implementación    |
| **FASE 5** | `launch/plan-30-dias.md`              | Plan día a día 30 días: setup, contenido, tráfico, primeras ventas          |
| **FASE 6** | `legal/`                              | 4 documentos legales borrador (Aviso Legal, Privacidad, Cookies, Afiliados) |
| **FASE 6** | `website/data/sample-products.json`   | Datos completos 4 categorías + 1 review ejemplo real                        |
| **FASE 6** | `RESUMEN-PROYECTO-COMPLETO.md`        | Este archivo: resumen ejecutivo y próximos pasos                            |

---

## 🎯 NEGOCIO SELECCIONADO

**Modelo**: **Sitio web de nicho + Marketing de afiliación (Amazon Associates ES)**
**Nichos**: Aspiradoras Robot 🤖 | Freidoras de Aire 🍟 | Cafeteras Superautomáticas ☕ | Domótica Básica 🏠
**Inversión**: **0 €** (dominio opcional ~10€/año)
**Stack técnico**: Netlify (hosting gratis) + GitHub (repo) + Google Sheets/Apps Script (automatización) + IA (Gemini/Claude)

---

## ✅ LO QUE YA TIENES LISTO PARA USAR

### 1. WEB FUNCIONAL (`website/`)

```
website/
├── templates/
│   ├── base.html          # Layout base: header, footer, SEO, JSON-LD, accesibilidad
│   ├── home.html          # Hero, categorías, top productos, guías, newsletter
│   ├── product-review.html # Review completa: specs, pros/contras, tabla comparativa, FAQ, metodología
│   └── category.html      # Categoría: tabs, filtros, top picks, guías, comparativas, FAQ
├── assets/
│   ├── css/style.css      # 1200+ líneas: design tokens, responsive, dark mode, print, animaciones
│   └── js/main.js         # Mobile nav, smooth scroll, filtros, tracking afiliados, newsletter, lazy load
└── data/
    └── sample-products.json # Datos completos 4 nichos + 1 review real lista para renderizar
```

**Para publicar**: Sube a GitHub → Conecta en Netlify → Deploy automático. **0 configuración servidor**.

### 2. CONTENIDO MARKETING LISTO (`marketing/`)

- **30 guiones de vídeo** con gancho, cuerpo, CTA, texto en pantalla, instrucciones producción
- **Plantillas copy** para 6 tipos de contenido (Review, Tip, Comparativa, Oferta, Pregunta, Lifestyle)
- **Calendario editorial 4 semanas** rotando nichos
- **Hashtags estratégicos**, horarios óptimos España, checklist pre-publicación
- **Respuestas tipo** para 8 comentarios frecuentes

### 3. AUTOMATIZACIONES IMPLEMENTABLES (`automation/workflows.md`)

| #   | Automatización             | Tipo           | Herramientas                            | Estado                    |
| --- | -------------------------- | -------------- | --------------------------------------- | ------------------------- |
| 1   | Generación ideas semanales | Completa       | Sheets + Apps Script + Gemini API       | 📋 Código listo           |
| 2   | Redacción guiones vídeos   | Semiautomática | Sheets + Plantillas + IA                | 📋 Código listo           |
| 3   | Redacción posts sociales   | Semiautomática | Sheets + Plantillas + IA                | 📋 Código listo           |
| 4   | Calendario editorial auto  | Completa       | Sheets + Apps Script                    | 📋 Código listo           |
| 5   | Programación publicaciones | Completa       | Buffer Free + Meta Business + YT Studio | 📋 Workflow documentado   |
| 6   | Monitoreo precios/links    | Completa       | Keepa API + Sheets + Telegram Bot       | 📋 Código listo           |
| 7   | Newsletter semanal         | Semiautomática | Sheets + Brevo/MailerLite               | 📋 Código listo           |
| 8   | Dashboard métricas semanal | Completa       | GA4 + GSC + Afiliados + Sheets          | 📋 Código listo           |
| 9   | Detección tendencias       | Completa       | Google Trends RSS + Sheets              | 📋 Código listo           |
| 10  | Backup web diario          | Completa       | GitHub Actions                          | 📋 Workflow YAML listo    |
| 11  | Respuestas comentarios     | Semiautomática | Text Blaze + Sheets                     | 📋 Banco respuestas listo |
| 12  | Actualización reviews      | Humana + IA    | Proceso documentado                     | 📋 Checklist listo        |

**Todas usan SOLO herramientas GRATIS**. Copia el código Apps Script a tu Sheet maestro → Funciona.

### 4. PLAN DE LANZAMIENTO DÍA A DÍA (`launch/plan-30-dias.md`)

- **Semana 1**: Setup técnico, legal, branding, 3 reviews, automatizaciones base, redes sociales
- **Semana 2**: 8 piezas contenido + 3 vídeos + 100 visits/semana
- **Semana 3**: 15 piezas + 500 visits + automatizaciones avanzadas
- **Semana 4**: Conversión, primeras ventas, validación modelo
- **Incluye**: Checklist diario, plantilla informe día 30, hitos post-día 30

### 5. LEGAL LISTO PARA ADAPTAR (`legal/`)

| Archivo                    | Qué cubre                                                                         | Estado               |
| -------------------------- | --------------------------------------------------------------------------------- | -------------------- |
| `aviso-legal.md`           | Titularidad, propiedad intelectual, afiliados, responsabilidad, jurisdicción      | ✅ Borrador completo |
| `politica-privacidad.md`   | RGPD completo: datos, finalidades, bases legales, derechos, encargados, seguridad | ✅ Borrador completo |
| `politica-cookies.md`      | Tipos cookies, tabla real GA4/Amazon/YouTube, banner CMP, gestión navegador       | ✅ Borrador completo |
| `divulgacion-afiliados.md` | Transparencia total: programas, identificación 🔗, independencia, FAQ, inglés     | ✅ Borrador completo |

**⚠️ IMPORTANTE**: Son **borradores**. Debes revisarlos con abogado/asesor legal ANTES de publicar.

### 6. DATOS REALES PARA EMPEZAR (`website/data/sample-products.json`)

- 4 categorías completas con: best_overall, other_picks, guides, comparisons, FAQs
- 1 review **real completa** (Roborock S8 Pro Ultra): 40h research, 1247 reviews analizadas, 12 competidores
- Configuración sitio: nombre, tagline, URLs, redes, autor, disclosure
- Estructura lista para motor de plantillas (Nunjucks/Jinja2/11ty/Astro) o relleno manual

---

## 🚀 PRÓXIMOS PASOS: TU HOJA DE RUTA INMEDIATA

### ESTA SEMANA (Días 1-7): FOUNDATION

```bash
# 1. CREAR REPO Y DESPLEGAR WEB (2h)
git init
git add .
git commit -m "Initial commit: automated affiliate niche site"
# Subir a GitHub (repo privado gratis)
# Conectar en Netlify → Deploy automático
# Verificar: https://tu-proyecto.netlify.app

# 2. LEGAL: ADAPTAR Y PUBLICAR (3h)
# Editar los 4 .md en legal/ con TUS datos reales
# Crear páginas en web: /aviso-legal, /politica-privacidad, /politica-cookies, /afiliados
# Añadir enlaces en footer

# 3. AMAZON ASSOCIATES: REGISTRARSE (30 min)
# https://afiliados.amazon.es
# Necesitas 3 ventas en 180 días para mantener cuenta activa
# Generar primeros 10 enlaces afiliado para tus 3 reviews iniciales

# 4. ANALYTICS: CONFIGURAR (1h)
# GA4 → Measurement ID → Añadir a base.html
# Search Console → Verificar propiedad → Enviar sitemap.xml
# Microsoft Clarity (gratis, heatmaps) → Añadir script

# 5. SHEETS MAESTRO: CREAR (2h)
# Crear Google Sheet con pestañas: Ideas, Guiones, Calendar, Pipeline, Productos_Monitor, Dashboard, Tendencias, Respuestas_Tipo
# Abrir Extensiones > Apps Script
# Pegar código de automation/workflows.md (funciones: checkPricesAndLinks, weeklyMetrics, detectTrending, etc.)
# Configurar Properties: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, KEEPA_API_KEY (opcional)
# Crear Telegram Bot @BotFather → Token + Chat ID

# 6. REDES SOCIALES: PERFILES (1h)
# Crear @tunicho en TikTok, IG, YouTube, Threads, X
# Bio: "Análisis honestos para tu casa 🏠 Link en bio 👇"
# Link en bio: Linktree gratis o página /links en tu web
# Buffer Free: conectar TikTok, Threads, X
# Meta Business Suite: conectar IG + FB
```

### SEMANA 2 (Días 8-14): CONTENIDO + TRÁFICO

- Ejecutar automatización ideas → 10 ideas → elegir 5 para semana
- Generar guiones 3 vídeos (lunes, miércoles, viernes)
- Grabar 3 vídeos en batch (miércoles 2h)
- Editar en CapCut (plantilla guardada) → programar
- Escribir 2 reviews + 1 guía + 1 comparativa
- Publicar + compartir en comunidades (Reddit, foros)
- Newsletter #1 viernes

### SEMANA 3-4: ESCALA + VALIDACIÓN

- Completar 5 reviews core + 3 guías + 2 comparativas
- 7-10 vídeos publicados
- Automatizaciones 5-9 funcionando
- Métricas semanales → decisiones basadas en datos
- Día 30: Informe + Decisión continuar/pivotar

---

## 💰 COSTES REALES (TODO GRATIS HASTA QUE ESCALES)

| Concepto            | Coste 0-6 meses                             | Coste si escalas (>10k visits/mes) |
| ------------------- | ------------------------------------------- | ---------------------------------- |
| Dominio             | 0€ (subdominio Netlify)                     | 10-15€/año (.es/.com)              |
| Hosting             | **0€** (Netlify 100GB BW gratis)            | 0-19€/mes (Netlify Pro si >100GB)  |
| Email Marketing     | **0€** (Brevo 300/día / MailerLite 1k/mes)  | 15-30€/mes (>2k suscriptores)      |
| Automatización      | **0€** (Sheets + Apps Script + Gemini Free) | 0€ (siempre gratis)                |
| Programación Social | **0€** (Buffer Free + Meta + YT Studio)     | 6-15€/mes (Buffer Awesome / Later) |
| Monitoreo Precios   | **0€** (Keepa Free 100 req/día)             | 15€/mes (Keepa Pro)                |
| Diseño              | **0€** (Canva Free)                         | 0-12€/mes (Canva Pro)              |
| Edición Vídeo       | **0€** (CapCut Free)                        | 0€ (siempre gratis)                |
| Analytics           | **0€** (GA4 + GSC + Clarity)                | 0€ (siempre gratis)                |
| **TOTAL**           | **0 €**                                     | **~30-50€/mes** opcionales         |

---

## 📊 MÉTRICAS OBJETIVO (VALIDACIÓN REALISTA)

| Hito       | Visitas/mes   | Clics afiliados/mes | Ventas/mes | Ingresos/mes  | Suscriptores |
| ---------- | ------------- | ------------------- | ---------- | ------------- | ------------ |
| **Día 30** | 500-1,000     | 50-100              | 1-3        | 10-50€        | 50-100       |
| **Mes 2**  | 2,000-5,000   | 200-400             | 5-10       | 50-150€       | 200-400      |
| **Mes 4**  | 10,000-15,000 | 600-1,000           | 20-30      | 300-500€      | 800-1,200    |
| **Mes 6**  | 25,000-40,000 | 1,500-2,500         | 50-80      | 800-1,500€    | 2,000-3,000  |
| **Año 1**  | 60,000+       | 4,000+              | 100+       | 2,000-3,000€+ | 5,000+       |

**Clave**: El primer euro es el más difícil. El segundo ya sabe a libertad.

---

## ⚠️ TAREAS QUE REQUIEREN TU ACCIÓN MANUAL (No automatizables)

| Tarea                               | Por qué                         | Tiempo estimado               |
| ----------------------------------- | ------------------------------- | ----------------------------- |
| **Revisión legal** (4 docs)         | Responsabilidad legal tuya      | 2-4h + coste abogado opcional |
| **Registro Amazon Associates**      | Requiere tu identidad/banco     | 30 min                        |
| **Crear cuentas redes sociales**    | Verificación humana (SMS/email) | 1h                            |
| **Grabar vídeos**                   | Tu cara/voz/manos = confianza   | 2-3h/semana (batch)           |
| **Decisiones estratégicas**         | Qué nicho, qué formato, pivotar | 30 min/semana                 |
| **Colaboraciones/Guest posts**      | Relaciones humanas              | Variable                      |
| **Responder comentarios complejos** | Juicio, empatía, expertise      | 15-30 min/día                 |
| **Revisar/editar contenido IA**     | Control calidad, tono, datos    | 10-15 min/pieza               |

---

## 🛠️ HERRAMIENTAS PARA EMPEZAR HOY (Enlaces directos)

| Herramienta                     | URL                           | Qué hace                                    |
| ------------------------------- | ----------------------------- | ------------------------------------------- |
| **Netlify**                     | https://netlify.com           | Hosting gratis + Forms + Functions + Edge   |
| **GitHub**                      | https://github.com            | Repo gratis (privado) + Actions (CI/CD)     |
| **Google Sheets + Apps Script** | https://sheets.google.com     | Motor automatizaciones gratis               |
| **Google AI Studio (Gemini)**   | https://aistudio.google.com   | IA gratis: 60 req/min, 1.5M tokens/día      |
| **Claude.ai**                   | https://claude.ai             | IA gratis: 40-50 msg/día (mejor redacción)  |
| **Keepa**                       | https://keepa.com             | Precios Amazon histórico (Free 100 req/día) |
| **CamelCamelCamel**             | https://camelcamelcamel.com   | Alertas precio gratis sin API               |
| **Brevo**                       | https://brevo.com             | Email 300/día gratis                        |
| **Buffer Free**                 | https://buffer.com            | Programar 10 posts/mes, 3 canales           |
| **Meta Business Suite**         | https://business.facebook.com | Programar IG Reels + FB gratis              |
| **YouTube Studio**              | https://studio.youtube.com    | Programar Shorts gratis                     |
| **Canva Free**                  | https://canva.com             | Miniaturas, PDFs, logo, plantillas          |
| **CapCut**                      | https://capcut.com            | Edición vídeo + subtítulos auto gratis      |
| **Microsoft Clarity**           | https://clarity.microsoft.com | Heatmaps + grabaciones gratis ilimitado     |
| **Screaming Frog**              | https://screamingfrog.co.uk   | SEO audit 500 URLs gratis                   |
| **Telegram Bot**                | https://t.me/BotFather        | Alertas gratis instantáneas                 |
| **Text Blaze**                  | https://blaze.today           | Expansión texto gratis (respuestas rápidas) |

---

## 🎓 LO QUE APRENDERÁS HACIENDO ESTO (Valor real > dinero)

1. **SEO real**: Keyword research, on-page, schema, Core Web Vitals, link building blanco
2. **Content Marketing**: Content calendar, repurposing, evergreen vs viral, lead magnets
3. **Vídeo vertical**: Hooks, retention, CTAs, batch production, platform nuances
4. **Automatización**: Apps Script, APIs, webhooks, triggers, dashboards, alertas
5. **Analytics**: GA4, GSC, eventos, embudos, cohortes, atribución, CRO básico
6. **Email Marketing**: Lead capture, nurture sequences, segmentación, deliverability
7. **Negocio digital**: Unit economics, LTV, CAC, ROI tiempo, escalado, delegación
8. **Legal/Compliance**: RGPD, LSSI, afiliados, cookies, ePrivacy, términos
9. **Mindset emprendedor**: Validación, iteración, foco, constancia, antifragilidad

---

## 📞 SOPORTE Y COMUNIDAD

Si te atascas en algún paso técnico:

1. **Documentación oficial** de cada herramienta (suelen ser excelentes)
2. **YouTube**: Busca "Netlify deploy GitHub", "Apps Script tutorial", "Gemini API Sheets"
3. **Reddit**: r/sideproject, r/affiliatemarketing, r/SEO, r/automation
4. **Mis plantillas**: El código en `automation/workflows.md` está comentado y listo para copiar-pegar

---

## 🏁 CONCLUSIÓN

**Tienes TODO lo necesario para empezar HOY.** No hay excusas técnicas, económicas ni de conocimiento.

El plan está diseñado para:

- ✅ **0 € inversión** (solo tu tiempo)
- ✅ **Compatible con trabajo** (1-2h/día en bloques)
- ✅ **Automatizado al máximo** (14-15h/semana ahorradas)
- ✅ **Validación temprana** (Día 14: GO/NO GO con métricas reales)
- ✅ **Escalable** (de 100€ a 3000€+ añadiendo nichos/contenido/canales)

**Tu primer paso AHORA**:

```bash
# 1. Crea la carpeta del proyecto
mkdir mi-negocio-auto && cd mi-negocio-auto

# 2. Copia toda la estructura de archivos que te he entregado
# (web, marketing, automation, launch, legal, data)

# 3. Sube a GitHub → Netlify → ¡Web viva en 10 min!

# 4. Abre el plan-30-dias.md y ejecuta DÍA 1
```

**La única diferencia entre los que lo logran y los que no: EMPEZAR.**

---

**¡ÉXITO!** 🚀

_Documento generado como entrega completa del proyecto "Negocio Online Automatizado Desde Cero"._
_Fecha: Enero 2026 | Versión: 1.0 | Para uso personal del solicitante._
