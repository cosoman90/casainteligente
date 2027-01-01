# CasaInteligente — Negocio online automatizado (afiliados Amazon ES)

Sitio estático de nicho (aspiradoras robot, freidoras de aire, cafeteras superautomáticas, domótica) con análisis honestos y enlaces de afiliado.

## Qué hay aquí

```
├── website/                # Sitio estático + motor de build
│   ├── build.py            # Genera website/dist/ desde plantillas Jinja
│   ├── templates/          # Plantillas HTML
│   ├── assets/             # CSS/JS
│   ├── data/sample-products.json   # Datos de categorías (editable)
│   └── dist/               # Salida generada (NO se commitea)
├── automation/Code.gs      # Google Apps Script listo para pegar
├── marketing/              # 30 guiones de vídeo + plantillas de copy
├── legal/                  # Borradores legales (revisar con abogado)
├── launch/plan-30-dias.md  # Plan día a día de lanzamiento
├── .github/workflows/backup.yml    # Backup diario a Releases
├── netlify.toml            # Build + publish + redirects + headers
└── .env.template           # Variables (copiar a .env, nunca commitear)
```

## Estado actual (2027-01-01)

- **LIVE**: https://cosoman90.github.io/casainteligente/ (GitHub Pages, repo público `cosoman90/casainteligente`)
- **Precios/specs validados en Amazon.es (2027-01-01)** por el asistente en el navegador: ver `launch/specs-validacion-*.md`. Enlaces actualizados con tag `casainteligente01-21`; modelos descatalogados sustituidos por sus equivalentes actuales (Conga 9990, Qrevo Edge 2, Rivelia, tado X…). Los precios son orientativos y cambian — revalidar antes de publicar/enviar campañas
- **Vídeos IA**: el pipeline de generación de vídeo no tiene créditos (OpenRouter HTTP 402) → **no se generó ningún vídeo**. `marketing/ai-video-scripts.md` contiene 7 guiones listos para generar manualmente con herramientas free (CapCut, Pika/Luma/Kling, ElevenLabs free)
- **Search Console**: propiedad verificada + `sitemap.xml` enviado (2027-01-01; el primer envío falló por URLs sin `/` final — corregido 2027-01-01 con canonical/links en trailing slash y re-enviado; «Última lectura» se actualiza tras el siguiente rastreo)
- **Indexación**: homepage **indexada** ("La URL está en Google"); indexación solicitada para `/mejores/`, 3 categorías y la review del Roborock S8 Pro Ultra
- **IndexNow**: enviado (Bing/Yandex), key file `/18e7b74bfa864a6285d568036d49b374.txt` activo
- **Afiliados**: Amazon Associates ES — ID `casainteligente01-21`, ASINs verificados 2026-12-31
- **GA4**: ✅ instalado (2027-01-01) — propiedad `CasaInteligente`, flujo web `https://cosoman90.github.io/casainteligente`, etiqueta de Google `GTM-T3KC5KH3` (Google Tag Manager, instalación manual recomendada) inyectada en `base.html`
- **Legal**: los 4 documentos son borradores — revisión legal obligatoria antes de monetizar

## Desarrollo local

```powershell
pip install -r requirements.txt   # jinja2 + markupsafe
python website/build.py           # genera website/dist/
python website/_verify.py         # verificación de enlaces y plantillas
cd website/dist && python -m http.server 8787   # vista previa en :8787
```

## Despliegue en Netlify (5 minutos)

1. Crea un repo vacío en GitHub (ej. `casainteligente`), **sin** README inicial.
2. En este directorio:
   ```powershell
   .\deploy.ps1 -RemoteUrl https://github.com/<tuusuario>/casainteligente.git
   ```
   (hace build → verify → commit → push; requiere git configurado y acceso push)
3. En https://app.netlify.com → _Add new site_ → _Import an existing project_ → GitHub → el repo.
   Netlify detecta `netlify.toml` automáticamente (`python website/build.py` + publish `website/dist`).
4. _Deploy site_. URL pública: `https://<nombre>.netlify.app`.

## Despliegue en GitHub Pages (alternativa gratuita)

Si no usas Netlify, el repo incluye `.github/workflows/pages.yml`: en cada push a `main`
construye el sitio con `website/pages_build.py` (antepone `/<repo>` a las rutas absolutas y
genera `.nojekyll`) y lo publica en Pages.

1. Sube el repo a GitHub.
2. Repo → _Settings → Pages_ → _Source: GitHub Actions_.
3. Push a `main` → el workflow `Deploy to GitHub Pages` crea la URL
   `https://<usuario>.github.io/<repo>/`.

Limitaciones: los formularios Netlify (newsletter, contacto) no funcionan en Pages
(static hosting, sin backend); el resto del sitio es 100% estático.

## Configuración post-deploy (sustituir placeholders)

| Variable / dato                          | Dónde                                                        | Cómo                                                                                                                                             |
| ---------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| ~~Enlaces afiliado `amzn.to/ejemplo-*`~~ | `website/data/sample-products.json`                          | ✅ Aplicado (2026-12-31): ASINs verificados en amazon.es con tag `casainteligente01-21`; modelos descatalogados llevan enlace de búsqueda tagged |
| Precios aproximados                      | idem                                                         | Actualizar o generarlos con Keepa                                                                                                                |
| `site_url`                               | `website/data/sample-products.json` → `site_config.site_url` | ✅ Aplicado (2026-12-31): `https://cosoman90.github.io/casainteligente`                                                                          |
| ~~GA4 Measurement ID~~                   | `base.html`                                                  | ✅ Aplicado (2027-01-01): etiqueta de Google `GTM-T3KC5KH3` inyectada tras `<head>`                                                              |
| Aviso legal / privacidad                 | `legal/*.md`                                                 | Revisar con asesor legal ANTES de publicar                                                                                                       |
| Author name & socials                    | `site_config`                                                | Tu nombre y handles reales                                                                                                                       |

> Nota sobre ASINs: al verificar en amazon.es (dic 2026), varios modelos
> recomendados estaban descatalogados o vendidos vía búsqueda (Roborock S8 Pro
> Ultra, Dreame L20 Ultra, Conga 9090 IA, Roborock Q8 Max, Cosori Premium II,
> Cosori Lite 3.8L, Ninja Foodi FT102EU, Cecofry Compact, Jura WE8, tado v3).
> Esos llevan enlace de búsqueda tagged en vez de dp/ASIN directo. Para una
> autoridad editorial real conviene actualizar las reviews a modelos vigentes
> (precios, especificaciones y pros/contras son orientativos, no datos en vivo).

## Automatizaciones (Google Sheets + Apps Script)

1. sheets.google.com → crear Google Sheet
2. Extensiones > Apps Script → pegar `automation/Code.gs`
3. Crear pestañas `Productos_Monitor`, `Tendencias_Detectadas`, `Dashboard_Semanal` (columnas en la cabecera de Code.gs)
4. Configuración > Propiedades del script: `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `KEEPA_API_KEY` (opcional)
5. Disparadores: `checkPricesAndLinks` cada 6h, `detectTrending` diario 10:00

## Verificación antes de publicar

- [ ] `python website/_verify.py` sin enlaces rotos
- [ ] Enlaces afiliado reales con tu tag de Amazon Associates
- [ ] Aviso legal, privacidad y cookies revisados por asesor
- [ ] Enlaces de afiliados funcionan (sin 404 en Amazon)
- [ ]GA4 + Search Console verificados
- [ ] robots.txt y sitemap.xml accesibles en el dominio final
