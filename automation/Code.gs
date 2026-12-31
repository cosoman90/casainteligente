/**
 * Code.gs — Automatizaciones del negocio (Google Apps Script)
 *
 * INSTALACIÓN (5 minutos):
 *   1. sheets.google.com → crear Google Sheet
 *   2. Extensiones > Apps Script → pegar este archivo completo
 *   3. Copia las columnas de cada pestaña (ver README/workflows.md):
 *      - "Productos_Monitor"  (ASIN, Título, URL_Afiliado, Precio_Actual,
 *                              Precio_Min_90d, Precio_Max_90d, %_Descuento,
 *                              Estado_Enlace, Última_Comprobación, Alerta_Activa)
 *      - "Tendencias_Detectadas" (Fecha, Fuente, Keyword, Volumen, URL, Estado, Notas)
 *      - "Dashboard_Semanal"  (Semana, Fecha, Sesiones, Usuarios, Conversiones,
 *                              Clicks_GSC, Impresiones, CTR, Posición,
 *                              Clicks_Afiliados, Pedidos, Ingresos, EPC,
 *                              Views_TikTok, Views_Reels, Views_Shorts, Clicks_Bio)
 *   4. Propiedades del script (Configuración > Propiedades del script):
 *      TELEGRAM_BOT_TOKEN   (de @BotFather)
 *      TELEGRAM_CHAT_ID     (de https://api.telegram.org/bot<TOKEN>/getUpdates)
 *      KEEPA_API_KEY        (opcional, https://keepa.com — 100 req/día gratis)
 *   5. Disparadores (Triggers):
 *      - checkPricesAndLinks   → cada 6 horas
 *      - detectTrending        → diario 10:00
 *      (weeklyMetrics se deja preparada; activarla tras conectar GA4+GSC)
 */

// ─────────────────────────────────────────────────────────────
// Alertas (Telegram con fallback a email)
// ─────────────────────────────────────────────────────────────
function sendAlert(message) {
  const props = PropertiesService.getScriptProperties();
  const token = props.getProperty('TELEGRAM_BOT_TOKEN');
  const chatId = props.getProperty('TELEGRAM_CHAT_ID');
  let sent = false;
  if (token && chatId) {
    try {
      UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
        method: 'post',
        payload: { chat_id: chatId, text: message },
        muteHttpExceptions: true,
      });
      sent = true;
    } catch (e) {
      console.error('Telegram error: ' + e);
    }
  }
  if (!sent) {
    try {
      MailApp.sendEmail(Session.getActiveUser().getEmail(), 'Alerta Afiliados', message);
    } catch (e) {
      console.error('Mail fallback error: ' + e);
    }
  }
}

// ─────────────────────────────────────────────────────────────
// 6) Monitoreo de precios y enlaces afiliados
// ─────────────────────────────────────────────────────────────
function checkPricesAndLinks() {
  const ss = SpreadsheetApp.getActive();
  const sheet = ss.getSheetByName('Productos_Monitor');
  if (!sheet) return;
  const data = sheet.getDataRange().getValues();

  for (let i = 1; i < data.length; i++) {
    const asin = String(data[i][0] || '').trim();
    const title = String(data[i][1] || '').trim();
    const affiliateUrl = String(data[i][2] || '').trim();
    if (!affiliateUrl) continue;

    const linkOk = checkAffiliateLink(affiliateUrl);

    // Precio vía Keepa (si no hay API key, se deja en blanco y solo se vigila el enlace)
    const price = getKeepaPrice(asin); // null si no configurada

    const now = new Date();
    if (price) {
      const discount = price.max90 > 0
        ? ((price.max90 - price.current) / price.max90 * 100).toFixed(1)
        : '0.0';
      sheet.getRange(i + 1, 4, 1, 6).setValues([[
        price.current, price.min90, price.max90, discount,
        linkOk ? 'OK' : 'ROTO', now,
      ]]);
      if (price.current <= price.min90 * 1.02) {
        sendAlert('PRECIO MÍNIMO 90d: ' + title + ' → ' + price.current + '€');
      }
      if (price.current > price.max90 * 0.97) {
        sheet.getRange(i + 1, 10).setValue('PRECAUCIÓN: precio alto');
      }
    } else {
      sheet.getRange(i + 1, 8, 1, 2).setValues([[linkOk ? 'OK' : 'ROTO', now]]);
    }

    if (!linkOk) {
      sendAlert('ENLACE ROTO: ' + title + ' — ' + affiliateUrl);
    }
  }
}

function checkAffiliateLink(url) {
  try {
    const res = UrlFetchApp.fetch(url, {
      method: 'head',
      followRedirects: true,
      muteHttpExceptions: true,
    });
    const code = res.getResponseCode();
    return code >= 200 && code < 400;
  } catch (e) {
    return false;
  }
}

function getKeepaPrice(asin) {
  const key = PropertiesService.getScriptProperties().getProperty('KEEPA_API_KEY');
  if (!key || !asin) return null;
  try {
    const url = 'https://api.keepa.com/product?key=' + key
      + '&domain=9&asin=' + encodeURIComponent(asin) + '&stats=90';
    const res = UrlFetchApp.fetch(url, { muteHttpExceptions: true });
    if (res.getResponseCode() !== 200) return null;
    const payload = JSON.parse(res.getContentText());
    const product = (payload.products && payload.products[0]) || null;
    if (!product || !product.stats) return null;
    const stats = product.stats;
    const current = stats.current && stats.current[0] ? stats.current[0] / 100 : null;
    const min90 = stats.minInInterval && stats.minInInterval[0] != null ? stats.minInInterval[0] / 100 : null;
    const max90 = stats.maxInInterval && stats.maxInInterval[0] != null ? stats.maxInInterval[0] / 100 : null;
    if (current == null) return null;
    return { current: current, min90: min90 || current, max90: max90 || current };
  } catch (e) {
    console.error('Keepa error: ' + e);
    return null;
  }
}

// ─────────────────────────────────────────────────────────────
// 9) Detección de tendencias (Google Trends España RSS)
// ─────────────────────────────────────────────────────────────
const NICHE_KEYWORDS = [
  'aspiradora', 'robot', 'freidora', 'airfryer', 'cafetera', 'espresso',
  'domotica', 'termostato', 'enchufe inteligente', 'bombilla', 'hogar',
];

function stripCdata(s) {
  return String(s || '').replace(/^<!\[CDATA\[/, '').replace(/\]\]>$/, '').trim();
}

function detectTrending() {
  const sheet = SpreadsheetApp.getActive().getSheetByName('Tendencias_Detectadas');
  if (!sheet) return;

  const rss = UrlFetchApp.fetch(
    'https://trends.google.es/trends/trendingsearches/daily/rss?geo=ES',
    { muteHttpExceptions: true }
  );
  if (rss.getResponseCode() !== 200) return;

  const text = rss.getContentText();
  const blocks = text.match(/<item>[\s\S]*?<\/item>/g) || [];

  const existing = sheet.getDataRange().getValues()
    .slice(1)
    .map(r => String(r[2] || '').toLowerCase());

  let fresh = 0;
  for (const block of blocks) {
    const pick = re => {
      const m = block.match(re);
      return m ? stripCdata(m[1]) : '';
    };
    const title = pick(/<title>([\s\S]*?)<\/title>/);
    const traffic = pick(/<ht:approx_traffic>([\s\S]*?)<\/ht:approx_traffic>/);
    const link = pick(/<link>([\s\S]*?)<\/link>/);

    const lower = title.toLowerCase();
    if (!title) continue;
    if (!NICHE_KEYWORDS.some(k => lower.indexOf(k) !== -1)) continue;
    if (existing.indexOf(lower) !== -1) continue;

    sheet.appendRow([new Date(), 'Google Trends ES', title, traffic, link, 'NUEVO', '']);
    fresh++;
  }

  if (fresh > 0) {
    sendAlert(fresh + ' tendencias nuevas del nicho detectadas. Revisa la hoja Tendencias_Detectadas.');
  }
}

// ─────────────────────────────────────────────────────────────
// 8) Métricas semanales — plantilla conectable
//    Requiere GA4_MEASUREMENT_ID/GA4_PROPERTY_ID + cuenta GSC con permisos.
//    Rellena los fetchers con las llamadas a las APIs (Analytics Data API
//    v1 / Search Console API) y activa el trigger lunes 7:00.
// ─────────────────────────────────────────────────────────────
function weeklyMetrics() {
  const dash = SpreadsheetApp.getActive().getSheetByName('Dashboard_Semanal');
  if (!dash) return;

  const week = Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'w-YYYY');

  // GA4 + GSC + afiliados: conectar APIs reales antes de activar este trigger.
  const ga4 = { sessions: null, users: null, conversions: null };
  const gsc = { clicks: null, impressions: null, ctr: null, position: null };
  const aff = { clicks: null, orders: null, revenue: null, epc: null };
  const social = { tiktok: null, reels: null, shorts: null, bioClicks: null };

  dash.appendRow([
    week, new Date(),
    ga4.sessions, ga4.users, ga4.conversions,
    gsc.clicks, gsc.impressions, gsc.ctr, gsc.position,
    aff.clicks, aff.orders, aff.revenue, aff.epc,
    social.tiktok, social.reels, social.shorts, social.bioClicks,
  ]);
}
