# Automatizaciones del Negocio
## Clasificación: Completas | Semiautomáticas | Humanas

---

## RESUMEN DE AUTOMATIZACIONES

| # | Proceso | Tipo | Herramientas | Frecuencia | Ahorro estimado |
|---|---------|------|--------------|------------|-----------------|
| 1 | Generación ideas contenido | Completa | IA (Gemini/Claude) + Sheets | Semanal | 2h/semana |
| 2 | Redacción guiones vídeos | Semiautomática | IA + Plantillas + Revisión | 3x/semana | 1.5h/semana |
| 3 | Redacción posts sociales | Semiautomática | IA + Plantillas + Revisión | Diario | 3h/semana |
| 4 | Calendario editorial | Completa | Sheets + Apps Script | Semanal | 30 min/semana |
| 5 | Programación publicaciones | Completa | Buffer/Meta Business Suite | 2x/semana | 1h/semana |
| 6 | Monitoreo precios/afiliados | Completa | Keepa API + Sheets + Alertas | Diario | 2h/semana |
| 7 | Newsletter semanal | Semiautomática | IA + Plantilla + Revisión | Semanal | 1h/semana |
| 8 | Análisis métricas semanal | Completa | Sheets + Apps Script + GA4 | Semanal | 1h/semana |
| 9 | Detección productos tendencia | Completa | Google Trends API + Sheets | Semanal | 1h/semana |
| 10 | Backup web + BD | Completa | GitHub Actions + Cron | Diario | - |
| 11 | Respuesta comentarios frecuentes | Semiautomática | Plantillas + Copilot | Diario | 2h/semana |
| 12 | Actualización reviews antiguas | Humana + IA ayuda | IA + Revisión manual | Mensual | 3h/mes |

**Total ahorro estimado: ~14-15 horas/semana**

---

## DETALLE POR AUTOMATIZACIÓN

---

### 1. GENERACIÓN DE IDEAS DE CONTENIDO (COMPLETA)
**Objetivo**: 30 ideas/vídeos mes sin bloqueo creativo

**Flujo**:
```
Trigger: Lunes 9:00 (Cron/Calendar)
  ↓
Apps Script en Google Sheets:
  1. Lee: Categorías, productos top, estacionalidad, últimos temas usados
  2. Prompt a Gemini Pro (via Vertex AI gratis / AI Studio):
     "Genera 10 ideas de vídeos TikTok/Reels para web afiliados [nicho].
      Categorías: [lista]. Últimos 20 temas: [lista]. Estacionalidad: [mes].
      Formato: Título | Gancho | Categoría | Producto estrella | Dificultad 1-5"
  3. Escribe en pestaña "Ideas_Nuevas" con columnas:
     Título | Gancho | Categoría | Producto | Dificultad | Estado | Fecha_Asignada
  4. Notifica por email/Telegram: "10 nuevas ideas listas para revisar"
```

**Prompt optimizado** (guardar en Sheets > Extensiones > Apps Script > Propiedades):
```
Eres experto en contenido viral TikTok/Reels para afiliados Amazon España.
Nichos: Aspiradoras robot, Airfryers, Cafeteras superautomáticas, Domótica básica.
Objetivo: Tráfico a web + comisiones afiliado.
Reglas:
- Gancho en <3 segundos
- Producto comprable en Amazon ES
- Comisión > 3%
- No repetir últimos 20 títulos
- Incluir 1 idea "tendencia viral" y 1 "evergreen"
Formato salida: CSV con cabeceras
```

**Coste**: $0 (Google AI Studio free tier: 60 req/min, 1500 req/día)

---

### 2. REDACCIÓN GUIONES VÍDEOS (SEMIAUTOMÁTICA)
**Objetivo**: Guiones listos para grabar en 10 min c/u

**Flujo**:
```
Trigger: Manual (cuando eliges 3 ideas de la semana)
  ↓
Interfaz: Google Sheet > Menú personalizado > "Generar Guión"
  ↓
Apps Script:
  1. Lee fila seleccionada (Título, Gancho, Categoría, Producto)
  2. Busca en pestaña "Datos_Producto": Specs, Pros, Contras, Precio, URL Afiliado
  3. Prompt a Claude/Gemini:
     "Redacta guión 30s TikTok usando plantilla [X].
      Producto: [datos]. Tono: Experto honesto, cercano.
      Estructura: Gancho(3s) → Cuerpo(20s) → CTA(5s).
      Incluye: Texto pantalla, Audio sugerido, B-roll necesario."
  4. Escribe en pestaña "Guiones" con columnas:
     Fecha | Título | Guión_Texto | Texto_Pantalla | Audio | Broll | Estado
  5. Notifica: "Guión listo: [Título] - Revisar y grabar"
```

**Tiempo humano**: 5-10 min revisión + ajustes por guión

---

### 3. REDACCIÓN POSTS SOCIALES (SEMIAUTOMÁTICA)
**Objetivo**: Copy listo para programar en 5 min c/u

**Flujo similar a guiones pero con plantillas por tipo**:
- Plantilla Review
- Plantilla Tip/Truco
- Plantilla Comparativa
- Plantilla Oferta
- Plantilla Pregunta/Encuesta

**Apps Script genera 5 variantes por pieza** (diferentes ganchos/ángulos) → Tú eliges la mejor → Programa.

---

### 4. CALENDARIO EDITORIAL AUTOMÁTICO (COMPLETA)
**Objetivo**: Calendario lleno 4 semanas vista sin esfuerzo

**Google Sheets estructura**:
```
Pestaña "Calendario": 
Cols: Semana | Lunes | Martes | Miércoles | Jueves | Viernes | Sábado | Domingo
      Cada celda: Tipo | Título | Producto | Plataformas | Estado | Link_Guión

Pestaña "Pipeline":
Cols: Idea | Guión | Grabado | Editado | Programado | Publicado | Métricas
```

**Automatización (Apps Script)**:
- Trigger diario 8:00: Mueve items según estado
- Trigger semanal lunes: Rellena huecos calendarios con ideas "Evergreen" pendientes
- Formato condicional: Rojo (atrasado), Amarillo (hoy), Verde (hecho), Azul (programado)
- Dashboard superior: KPIs semana (pendientes, grabados, publicados, views estimados)

---

### 5. PROGRAMACIÓN PUBLICACIONES (COMPLETA)
**Herramientas GRATIS combinadas**:

| Plataforma | Herramienta | Cómo automatizar |
|------------|-------------|------------------|
| Instagram Reels + FB | Meta Business Suite | Programar nativamente (gratis, nativo) |
| TikTok | Buffer Free (10/mes) | Cola en Buffer → Auto-publish |
| YouTube Shorts | YouTube Studio | Programar nativamente |
| Threads / X | Buffer Free / TweetDeck | Programar en cola |

**Workflow semanal (30 min viernes)**:
```
1. Abre Meta Business Suite → Programa Reels Lunes-Miércoles
2. Abre Buffer → Añade TikTok Jueves-Viernes + Threads/X diario
3. Abre YouTube Studio → Programa Shorts Martes-Jueves
4. Verifica: Todos tienen miniaturas, subtítulos, hashtags, CTA, link bio actualizado
5. Marca "Programado" en Sheets Pipeline
```

**Alternativa 100% nativa (0 herramientas externas)**:
- Instagram: Programar en app (profesional) o Meta Business Suite web
- TikTok: Programar en tiktok.com (creador) - hasta 10 días
- YouTube: Programar en studio.youtube.com
- Threads/X: Programar en buffer.com free o nativo en X (Premium) / Threads (web)

---

### 6. MONITOREO PRECIOS Y ENLACES AFILIADOS (COMPLETA)
**Crítico**: Enlaces rotos = 0 comisiones. Precios erróneos = confianza perdida.

**Stack GRATIS**:
- **Keepa API** (gratis: 100 req/día, pago $15/mes para más) → Precios Amazon histórico
- **Google Sheets** + **Apps Script** → Motor
- **Telegram Bot** / **Email** → Alertas

**Implementación**:

**Pestaña "Productos_Monitor" en Sheets**:
| ASIN | Título | URL_Afiliado | Precio_Actual | Precio_Min_90d | Precio_Max_90d | %_Descuento | Estado_Enlace | Última_Comprobación | Alerta_Activa |

**Apps Script (trigger cada 6h)**:
```javascript
function checkPricesAndLinks() {
  const sheet = SpreadsheetApp.getActive().getSheetByName('Productos_Monitor');
  const data = sheet.getDataRange().getValues();
  
  data.slice(1).forEach((row, i) => {
    const asin = row[0];
    const affiliateUrl = row[2];
    
    // 1. Check enlace afiliado (HEAD request)
    const linkOk = checkAffiliateLink(affiliateUrl);
    
    // 2. Precio via Keepa (si API key configurada)
    const priceData = getKeepaPrice(asin); // {current, min90, max90, availability}
    
    // 3. Actualizar fila
    sheet.getRange(i+2, 4, 1, 6).setValues([[
      priceData.current, priceData.min90, priceData.max90,
      ((priceData.max90 - priceData.current) / priceData.max90 * 100).toFixed(1),
      linkOk ? 'OK' : 'ROTO',
      new Date()
    ]]);
    
    // 4. Alertas
    if (!linkOk) sendAlert(`🔴 ENLACE ROTO: ${row[1]} - ${affiliateUrl}`);
    if (priceData.current <= priceData.min90 * 1.02) {
      sendAlert(`🟢 PRECIO MÍNIMO: ${row[1]} a ${priceData.current}€ (mín: ${priceData.min90}€)`);
    }
    if (priceData.current > priceData.max90 * 0.95) {
      // Precio cerca del máximo - no recomendar ahora
      sheet.getRange(i+2, 10).setValue('PRECAUCIÓN');
    }
  });
}

function checkAffiliateLink(url) {
  try {
    const response = UrlFetchApp.fetch(url, {method: 'head', followRedirects: true, muteHttpExceptions: true});
    return response.getResponseCode() === 200 || response.getResponseCode() === 302;
  } catch (e) {
    return false;
  }
}

function sendAlert(message) {
  // Telegram Bot API (gratis)
  const botToken = PropertiesService.getScriptProperties().getProperty('TELEGRAM_BOT_TOKEN');
  const chatId = PropertiesService.getScriptProperties().getProperty('TELEGRAM_CHAT_ID');
  if (botToken && chatId) {
    UrlFetchApp.fetch(`https://api.telegram.org/bot${botToken}/sendMessage`, {
      method: 'post',
      payload: {chat_id: chatId, text: message, parse_mode: 'HTML'}
    });
  }
  // Email fallback
  MailApp.sendEmail(Session.getActiveUser().getEmail(), 'Alerta Afiliados', message);
}
```

**Configuración inicial (una vez)**:
1. Crear bot Telegram: @BotFather → `/newbot` → Guardar token
2. Obtener chat_id: Escribe al bot → Visita `https://api.telegram.org/bot<TOKEN>/getUpdates`
3. En Apps Script: Propiedades del script → Añadir `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID`
4. Keepa API (opcional): Registrarse en keepa.com → API → Añadir `KEEPA_API_KEY` en propiedades

**Coste**: $0 (Keepa free tier suficiente para ~50 productos principales)

---

### 7. NEWSLETTER SEMANAL (SEMIAUTOMÁTICA)
**Objetivo**: Email valor cada viernes en 20 min

**Estructura fija**:
```
Asunto: [Emoji] [Beneficio principal] + [Curiosidad/Número]

1. 🎯 ANÁLISIS DE LA SEMANA: [1 producto estrella - 150 palabras]
2. 💡 TRUCO AHORRA-TIEMPO: [1 tip aplicable ya - 100 palabras]  
3. 📉 OFERTA REAL: [1 producto precio mínimo - 100 palabras]
4. ❓ PREGUNTA DE LA COMUNIDAD: [Respuesta a duda frecuente - 100 palabras]
5. 🔗 ENLACES ÚTILES: [3-4 links: review, comparativa, herramienta, receta]
6. 📊 DATO CURIOSO: [Estadística interesante del nicho]
7. Footer: Unsubscribe | Web | Contacto | Aviso afiliados
```

**Automatización**:
- Trigger: Viernes 10:00
- Apps Script:
  1. Lee "Calendario" → Qué se publicó esta semana
  2. Lee "Ofertas_Detectadas" → Top 1 precio mínimo
  3. Lee "Preguntas_Comunidad" → Top 1 sin responder
  4. Genera borrador con plantilla + datos → Google Doc
  5. Notifica: "Newsletter lista para revisar: [Link Doc]"
- Humano: 15 min revisar, personalizar intro, enviar desde MailerLite/Brevo (gratis 300 emails/día)

---

### 8. ANÁLISIS MÉTRICAS SEMANAL (COMPLETA)
**Dashboard automático en Google Sheets**

**Fuentes de datos**:
- Google Analytics 4 (GA4) → Tráfico, páginas top, conversiones
- Search Console → Impresiones, clics, CTR, posición media
- Amazon Associates API / Reportes CSV → Clics, pedidos, comisiones
- Meta/TikTok/YouTube APIs → Views, engagement, CTR link bio

**Apps Script (trigger lunes 7:00)**:
```javascript
function weeklyMetrics() {
  const ss = SpreadsheetApp.getActive();
  const dash = ss.getSheetByName('Dashboard_Semanal');
  const week = getWeekNumber(new Date());
  
  // 1. GA4 (via Analytics Data API v1 - gratis)
  const ga4 = fetchGA4Metrics(); // {sessions, users, pageviews, conversions, topPages}
  
  // 2. Search Console (via API - gratis)
  const gsc = fetchGSCMetrics(); // {clicks, impressions, ctr, position, topQueries}
  
  // 3. Afiliados (parse CSV descargado manual o API si disponible)
  const aff = parseAffiliateCSV(); // {clicks, orders, revenue, epc, topProducts}
  
  // 4. Social (manual input o APIs limitadas)
  const social = getSocialMetrics(); // {tiktok_views, reels_views, shorts_views, bio_clicks}
  
  // Escribir fila nueva
  dash.appendRow([
    week, new Date(),
    ga4.sessions, ga4.users, ga4.conversions,
    gsc.clicks, gsc.impressions, gsc.ctr, gsc.position,
    aff.clicks, aff.orders, aff.revenue, aff.epc,
    social.tiktok, social.reels, social.shorts, social.bioClicks
  ]);
  
  // Alertas automáticas
  if (ga4.sessions < previousWeek * 0.8) sendAlert(`📉 Tráfico -20% vs semana anterior`);
  if (aff.revenue < previousWeek * 0.7) sendAlert(`📉 Comisiones -30% vs semana anterior`);
  if (gsc.position > previousWeek * 1.2) sendAlert(`📉 Posición media empeorada`);
}
```

**Dashboard visual** (hoja separada con gráficos):
- Líneas: Tráfico, Comisiones, Posición media
- Barras: Top páginas, Top productos, Top queries
- KPIs tarjetas: Sesiones, Conversiones, Ingresos, EPC, CTR bio

---

### 9. DETECCIÓN PRODUCTOS TENDENCIA (COMPLETA)
**Objetivo**: Ser los primeros en reseñar lo que se va a vender

**Fuentes**:
- Google Trends (Daily Search Trends + Real-time) → API no oficial / RSS
- Amazon Best Sellers / Movers & Shakers → Scraping ligero / RSS
- TikTok Creative Center / Hashtags tendencia → Manual semanal
- Keepa "Deals" / "Price Drops" → API

**Apps Script (trigger diario 10:00)**:
```javascript
function detectTrending() {
  const trends = [];
  
  // 1. Google Trends España RSS
  const gtrends = parseRSS('https://trends.google.es/trends/trendingsearches/daily/rss?geo=ES');
  trends.push(...gtrends.filter(t => matchesNiche(t.title)).map(t => ({
    source: 'Google Trends',
    keyword: t.title,
    traffic: t.traffic,
    url: t.link
  })));
  
  // 2. Amazon Movers & Shakers (categorías Hogar/Cocina)
  // Requiere scraping cuidadoso o API de tercero
  
  // 3. Keepa Deal Alerts (si API)
  
  // Escribir en hoja "Tendencias_Detectadas"
  const sheet = SpreadsheetApp.getActive().getSheetByName('Tendencias_Detectadas');
  trends.forEach(t => {
    // Evitar duplicados últimos 7 días
    if (!existsRecent(t.keyword)) {
      sheet.appendRow([new Date(), t.source, t.keyword, t.traffic || '', t.url || '', 'NUEVO', '']);
    }
  });
  
  // Notificar si >3 tendencias nuevas
  if (trends.length > 3) sendAlert(`🔥 ${trends.length} tendencias nuevas detectadas. Revisar hoja.`);
}
```

**Revisión humana (5 min/día)**: Marcar "Revisar", "Descartar", "Planificar contenido"

---

### 10. BACKUP WEB + BASE DE DATOS (COMPLETA)
**GitHub Actions (gratis para repos públicos/privados)**

**`.github/workflows/backup.yml`**:
```yaml
name: Daily Backup
on:
  schedule:
    - cron: '0 3 * * *'  # 3:00 UTC cada día
  workflow_dispatch:

jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Backup website files
        run: |
          tar -czf website-backup-$(date +%F).tar.gz website/
          
      - name: Upload to GitHub Release
        uses: softprops/action-gh-release@v1
        with:
          tag_name: backup-$(date +%F)
          name: "Backup $(date +%F)"
          files: website-backup-$(date +%F).tar.gz
          draft: false
          prerelease: true
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          
      - name: Cleanup old backups (keep 30 days)
        run: |
          gh release list --limit 100 --json tagName,createdAt | \
          jq -r '.[] | select(.createdAt < "'$(date -d '30 days ago' -Iseconds)'") | .tagName' | \
          xargs -r gh release delete
```

**Para base de datos (si usas Netlify DB / Supabase / PlanetScale)**:
- Cada proveedor tiene backups automáticos gratis
- Verificar en panel: Settings → Backups → Retention 7-30 días

---

### 11. RESPUESTA COMENTARIOS FRECUENTES (SEMIAUTOMÁTICA)
**Banco de respuestas en Google Sheets**:

**Pestaña "Respuestas_Tipo"**:
| Trigger_Palabra | Respuesta | Variables | Uso_Contador |
|-----------------|-----------|-----------|--------------|
| "cuál recomiendas" | "Depende: [resumen]. Mi comparativa completa en bio 👆 [link]" | {categoria} | 45 |
| "merece la pena" | "Para mí SÍ por [razón]. Si tú [condición], igual no. Detalles en web 🔗" | {producto} | 32 |
| "dónde compraste" | "En [tienda] via mi link (mismo precio, me apoyas). Bio 👆" | {tienda} | 28 |
| "muy caro" | "Entiendo. Alternativa <X€: [modelo]. Lista 'Presupuesto' en bio 👆" | {precio_max} | 19 |
| "funciona con alexa" | "Sí/No. Los compatibles marco con 🏷️ en comparativa. Bio 👆" | {compatibilidad} | 15 |

**Uso**:
- Copiar/pegar manual (30 seg/respuesta)
- O extensión navegador tipo "Text Blaze" / "Auto Text Expander" (gratis)
- O GitHub Copilot en textarea: Escribe trigger → Tab → Completa

---

### 12. ACTUALIZACIÓN REVIEWS ANTIGUAS (HUMANA + IA)
**Proceso mensual (1-2 horas)**:

**Apps Script ayuda**:
- Trigger 1 de cada mes: Identifica reviews >6 meses sin actualizar
- Genera lista en hoja "Reviews_Actualizar" con: URL, Título, Edad, Último_precio, Cambios_detectados

**Humano + IA**:
1. Abre review antigua
2. Prompt a IA: "Actualiza esta review 2026. Producto: [datos actuales]. Mantén estructura. Marca cambios con [ACTUALIZADO 2026]."
3. Revisa, ajusta, publica
4. Marca "Actualizada" en Sheets

**Criterios actualización**:
- Nuevo modelo sustituye al analizado
- Precio cambió >20%
- Nueva versión firmware/app cambia funcionalidad
- Competidores nuevos relevantes
- Tus opiniones cambiaron tras uso largo

---

## HERRAMIENTAS GRATIS RESUMEN

| Categoría | Herramienta | Plan Gratis | Uso |
|-----------|-------------|-------------|-----|
| **Automatización** | Google Apps Script | Ilimitado | Motor principal |
| **Datos** | Google Sheets | Ilimitado | BD, Dashboard, Calendar |
| **IA Texto** | Google AI Studio (Gemini) | 60 req/min, 1.5M tokens/día | Guiones, posts, ideas |
| **IA Texto** | Claude.ai (web) | 40-50 msg/día | Revisión, ideas complejas |
| **IA Texto** | ChatGPT Free | Ilimitado (GPT-3.5) | Borradores rápidos |
| **Programación** | Meta Business Suite | Ilimitado | IG Reels + FB |
| **Programación** | Buffer Free | 10 posts/mes, 3 canales | TikTok, Threads, X |
| **Programación** | YouTube Studio | Ilimitado | Shorts |
| **Monitoreo Precios** | Keepa API | 100 req/día gratis | Precios Amazon |
| **Tendencias** | Google Trends RSS | Ilimitado | Keywords tendencia |
| **Alertas** | Telegram Bot | Ilimitado | Notificaciones instantáneas |
| **Email** | Brevo / MailerLite | 300-1000 emails/día | Newsletter |
| **Analytics** | GA4 + Search Console | Ilimitado | Tráfico, SEO |
| **Backup** | GitHub Actions | 2000 min/mes | Backup web |
| **Diseño** | Canva Free | Ilimitado | Miniaturas, gráficos |
| **Edición Vídeo** | CapCut | Ilimitado | Edición móvil/PC |
| **Subtítulos** | CapCut Auto-caption | Ilimitado | Accesibilidad |
| **Expansión Texto** | Text Blaze / Espanso | Gratis | Respuestas rápidas |

---

## ROADMAP IMPLEMENTACIÓN (Orden de prioridad)

### Semana 1: Fundamentos
- [ ] Google Sheets maestro con todas pestañas
- [ ] Google Apps Script proyecto base
- [ ] Telegram Bot para alertas
- [ ] Buffer Free + Meta Business Suite configurados
- [ ] Canva kit marca (plantillas miniatura, Stories)

### Semana 2: Contenido
- [ ] Automatización 1: Generación ideas (Apps Script + Gemini)
- [ ] Automatización 2: Guiones (Apps Script + Plantillas)
- [ ] Automatización 3: Posts sociales (Apps Script + Plantillas)
- [ ] Automatización 4: Calendario editorial (Apps Script)

### Semana 3: Monitoreo y Distribución
- [ ] Automatización 5: Programación (Workflow manual documentado)
- [ ] Automatización 6: Monitoreo precios (Keepa + Apps Script)
- [ ] Automatización 7: Newsletter (Apps Script + Brevo)
- [ ] Automatización 10: Backup (GitHub Actions)

### Semana 4: Análisis y Optimización
- [ ] Automatización 8: Métricas dashboard (GA4 + GSC + Apps Script)
- [ ] Automatización 9: Tendencias (Google Trends RSS + Apps Script)
- [ ] Automatización 11: Respuestas tipo (Text Blaze + Sheets)
- [ ] Automatización 12: Proceso actualización reviews (Documentado)

### Mantenimiento continuo:
- **Diario (5 min)**: Revisar alertas Telegram, responder comentarios
- **Semanal (30 min viernes)**: Programar contenido, revisar newsletter, ver dashboard
- **Mensual (2h)**: Actualizar reviews antiguas, limpiar Sheets, revisar estrategia

---

## COSTE TOTAL MENSUAL: **0 €**

Todo funciona en tiers gratuitos de servicios existentes. Único coste potencial futuro:
- Keepa API Pro ($15/mes) si monitorizas >100 productos
- Buffer Awesome ($6/mes) si necesitas >10 posts/mes en TikTok
- Brevo/MailerLite pago si lista >1000 suscriptores

**Hasta entonces: 0 € garantizado.**