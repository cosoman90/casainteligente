# Política de Cookies

## Borrador sujeto a revisión legal profesional

**Última actualización**: Enero 2027
**Versión**: 1.0

---

## 1. QUÉ SON LAS COOKIES

Las cookies son pequeños archivos de texto que los sitios web almacenan en tu navegador cuando los visitas. Permiten recordar información sobre tu visita (idioma, preferencias, sesión, estadísticas) para mejorar tu experiencia en futuras visitas.

Otras tecnologías similares: **LocalStorage, SessionStorage, píxeles de seguimiento, fingerprinting**. Esta política cubre todas ellas bajo el término genérico "cookies".

---

## 2. TIPOS DE COOKIES SEGÚN SU FINALIDAD

| Categoría                                    | Finalidad                                                                                                                                       | Consentimiento                                                                                  |
| -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| **Técnicas / Necesarias**                    | Permiten el funcionamiento básico: navegación, seguridad, sesión, preferencias de consentimiento. Sin ellas el sitio no funciona correctamente. | **No requieren consentimiento** (Art. 22.2 LSSI / Art. 6.1.f RGPD - interés legítimo)           |
| **Analíticas / Estadísticas**                | Miden cómo interactúan los usuarios: páginas vistas, tiempo, origen, dispositivo. Ayudan a mejorar contenidos y usabilidad.                     | **Requieren consentimiento** (Art. 6.1.a RGPD)                                                  |
| **De preferencias / Personalización**        | Recuerdan tus elecciones: idioma, región, tema claro/oscuro, productos vistos recientemente.                                                    | **Requieren consentimiento** (salvo que sean estrictamente necesarias para servicio solicitado) |
| **De marketing / Publicidad comportamental** | Rastrean tu navegación para mostrar anuncios personalizados en otros sitios. Crean perfiles de intereses.                                       | **Requieren consentimiento explícito** (Art. 6.1.a RGPD)                                        |
| **De afiliados / Redes sociales**            | Permiten botones "Compartir", enlaces de afiliado trackeados, píxeles de conversión.                                                            | **Requieren consentimiento**                                                                    |

---

## 3. COOKIES QUE UTILIZA ESTE SITIO WEB

### 3.1 Cookies Técnicas / Necesarias (Siempre activas)

| Nombre           | Proveedor        | Finalidad                                                             | Duración     |
| ---------------- | ---------------- | --------------------------------------------------------------------- | ------------ |
| `cookie_consent` | Propia           | Guarda tus preferencias de consentimiento (qué categorías aceptaste)  | 1 año        |
| `session_id`     | Propia / Netlify | Identifica tu sesión para formularios, carrito (si aplica), seguridad | Sesión / 24h |
| `csrf_token`     | Propia           | Protección contra ataques CSRF en formularios                         | Sesión       |
| `language`       | Propia           | Recuerda tu idioma preferido (es)                                     | 1 año        |

**Base legal**: Interés legítimo (Art. 6.1.f RGPD) / Excepción Art. 22.2 LSSI. **No se pueden desactivar** desde el banner, pero puedes bloquearlas en tu navegador (el sitio puede no funcionar bien).

---

### 3.2 Cookies Analíticas (Requieren tu consentimiento)

| Nombre         | Proveedor          | Finalidad                                  | Duración |
| -------------- | ------------------ | ------------------------------------------ | -------- |
| `_ga`          | Google Analytics 4 | Distingue usuarios únicos (ID anonimizado) | 14 meses |
| `_ga_XXXXXXXX` | Google Analytics 4 | Persiste estado de sesión                  | 14 meses |
| `_gid`         | Google Analytics 4 | Distingue usuarios (24h)                   | 24 horas |
| `_gat`         | Google Analytics 4 | Limita porcentaje de peticiones            | 1 minuto |

**Configuración de privacidad aplicada**:

- **IP anonimizada** (`anonymize_ip: true`) → Último octeto truncado antes de almacenar.
- **Google Signals DESACTIVADO** → No cruza datos con cuentas Google logueadas.
- **Compartir datos con Google DESACTIVADO** → Solo para analítica del sitio.
- **Duración reducida**: 14 meses (mínimo GA4) + eliminación automática.

**Base legal**: Consentimiento (Art. 6.1.a RGPD). **Puedes rechazarlas** en el banner.

**Más info**: [Política de privacidad de Google Analytics](https://policies.google.com/privacy?hl=es)

---

### 3.3 Cookies de Afiliados / Tracking de Conversión (Requieren consentimiento)

Cuando haces clic en un enlace de afiliado (🔗), la tienda de destino (Amazon.es, etc.) puede colocar sus propias cookies para rastrear la venta y asignarnos comisión. **Nosotros no controlamos ni accedemos a esas cookies**.

| Proveedor                         | Finalidad                                                | Control                                                                                                                    |
| --------------------------------- | -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Amazon Associates (Amazon EU)** | Cookie de sesión + tracking 24h para atribución de venta | Gestionada por Amazon. Ver [Política cookies Amazon](https://www.amazon.es/gp/help/customer/display.html?nodeId=201909010) |
| **Otros programas afiliados**     | Según cada programa (Awin, TradeTracker, etc.)           | Gestionadas por cada red                                                                                                   |

**Base legal**: Consentimiento (Art. 6.1.a RGPD) para la colocación del enlace trackeado. La cookie la pone el comerciante, no nosotros.

---

### 3.4 Cookies de Terceros Integrados (Requieren consentimiento)

| Servicio                               | Finalidad                                                 | Cookies típicas                              |
| -------------------------------------- | --------------------------------------------------------- | -------------------------------------------- |
| **YouTube (vídeos incrustados)**       | Reproducción, preferencias, analíticas de vídeo           | `YSC`, `VISITOR_INFO1_LIVE`, `PREF` (Google) |
| **Twitter/X (tuits incrustados)**      | Visualización, analíticas                                 | `guest_id`, `personalization_id`             |
| **Instagram/Meta (posts incrustados)** | Visualización, analíticas                                 | `datr`, `dpr`, `wd`                          |
| **Google Fonts (fuentes web)**         | Carga de tipografías (sin cookies, pero request a Google) | Ninguna (request anonimizado)                |

**Nota**: Intentamos usar **modo "privacy-enhanced" / "no-cookie"** donde está disponible (ej. `youtube-nocookie.com`). Si no está disponible, estas cookies solo se cargan si das consentimiento a "Cookies de terceros" o "Marketing".

---

## 4. BANNER DE CONSENTIMIENTO (CMP)

Al acceder por primera vez (o tras borrar cookies), verás un banner con:

1. **Botón "Aceptar todas"**: Activa analíticas + afiliados + terceros.
2. **Botón "Rechazar no necesarias"**: Solo técnicas activas.
3. **Enlace "Configurar" / "Más opciones"**: Panel granular por categorías.
4. **Enlace a esta Política de Cookies**.
5. **Información clara**: "Usamos cookies propias y de terceros para analizar el tráfico, mejorar la web y gestionar enlaces de afiliado. Puedes aceptar, rechazar o configurar."

**Requisitos cumplidos (Guía AEPD / RGPD)**:

- ✅ Información por capas (banner + política completa)
- ✅ Consentimiento libre, informado, específico, inequívoco (acción clara: click botón)
- ✅ Granularidad por finalidades (no todo o nada)
- ✅ Fácil retirada del consentimiento (icono flotante / pie de página "Configurar cookies")
- ✅ Registro de consentimientos (fecha, IP anonimizada, categorías aceptadas, versión política)
- ✅ No "cookie walls" (no se bloquea acceso al contenido por rechazar)

**Implementación técnica**: Usamos **cookie-consent script ligero propio** (sin CMP externas que carguen scripts extra). Guarda preferencias en `cookie_consent` (LocalStorage + cookie).

---

## 5. CÓMO GESTIONAR / ELIMINAR COOKIES

### 5.1 Desde nuestro banner (en cualquier momento)

- Click en icono **🍪 "Configurar cookies"** (esquina inferior / pie de página)
- Modifica preferencias por categorías
- Click "Guardar preferencias"

### 5.2 Desde tu navegador (control total)

Todos los navegadores permiten ver, bloquear, eliminar cookies:

| Navegador   | Ruta típica                                                                   |
| ----------- | ----------------------------------------------------------------------------- |
| **Chrome**  | Configuración → Privacidad y seguridad → Cookies y otros datos de sitios      |
| **Firefox** | Configuración → Privacidad y seguridad → Cookies y datos del sitio            |
| **Safari**  | Preferencias → Privacidad → Gestionar datos de sitios web                     |
| **Edge**    | Configuración → Cookies y permisos del sitio → Administrar y eliminar cookies |
| **Brave**   | Configuración → Escudos → Cookies                                             |

**Ejemplo: Eliminar solo nuestras cookies**:

1. Abre la gestión de cookies de tu navegador
2. Busca `[tudominio.com]`
3. Elimina las que quieras (o todas)
4. Recarga la página → Volverá a salir el banner

### 5.3 Extensiones recomendadas (opcional)

- **uBlock Origin** (bloqueo tracker + cookies terceros)
- **Privacy Badger** (aprendizaje automático de trackers)
- **Cookie AutoDelete** (elimina cookies al cerrar pestaña)
- **I Don't Care About Cookies** (oculta banners - úsalo con criterio)

---

## 6. COOKIES Y PROTECCIÓN DE DATOS (RGPD)

### Datos personales en cookies

- **IP anonimizada** en Google Analytics → Dato personal pseudonimizado.
- **ID de usuario GA4** (`_ga`) → Identificador aleatorio, no vinculado a tu identidad real por nosotros.
- **Consentimiento** (`cookie_consent`) → Almacena categorías aceptadas + timestamp + hash IP (para prueba).

### Tus derechos sobre cookies (Art. 15-22 RGPD)

- **Acceso**: Qué cookies tenemos, qué datos contienen.
- **Supresión**: Pedirnos que eliminemos tus datos de cookies (borramos `cookie_consent` y datos GA4 asociados a tu ID).
- **Oposición**: Rechazar analíticas / marketing via banner o navegador.
- **Portabilidad**: Recibir tu `cookie_consent` en JSON (poco útil práctico).

**Ejercicio**: Email a `[tu@email.com]` asunto "Derechos Cookies".

---

## 7. ACTUALIZACIONES DE ESTA POLÍTICA

Revisaremos esta política al menos **anualmente** o cuando:

- Cambien las cookies que usamos (nuevos servicios, proveedores).
- Cambie la normativa (AEPD, RGPD, ePrivacy).
- Cambie nuestra configuración técnica (ej. activar Google Signals).

La versión actualizada se publicará aquí con nueva fecha. Si los cambios son sustanciales, mostraremos aviso en el banner de consentimiento para renovar tu elección.

---

## 8. CONTACTO

Dudas sobre esta Política de Cookies o tus preferencias:

**Email**: [tu@email.com]
**Asunto**: "Política de Cookies"

---

## ANEXO: TEXTO PARA BANNER (Capa 1 - Texto visible en banner)

### Versión corta (Banner principal):

> **Usamos cookies propias y de terceros** para analizar el tráfico, mejorar la web y gestionar enlaces de afiliado (🔗). Puedes **aceptar todas**, **rechazar las no necesarias** o **configurar tus preferencias**. Más información en nuestra [Política de Cookies](/politica-cookies).
>
> [Aceptar todas] [Rechazar no necesarias] [Configurar]

### Versión panel granular (Capa 2 - Al click "Configurar"):

> **Configura tus preferencias de cookies**
>
> **☑ Técnicas / Necesarias** (Siempre activas)  
> _Permiten navegación, seguridad, guardar tus preferencias. No se pueden desactivar._
>
> **☐ Analíticas / Estadísticas**  
> _Google Analytics 4 (IP anonimizada). Nos ayudan a mejorar contenidos. [Más info](/politica-cookies#analiticas)_
>
> **☐ Afiliados / Tracking conversión**  
> _Enlaces a Amazon/es y otras tiendas con cookie de atribución de venta. [Más info](/politica-cookies#afiliados)_
>
> **☐ Terceros / Redes sociales**  
> _Vídeos YouTube, tuits X, posts Instagram incrustados. [Más info](/politica-cookies#terceros)_
>
> [Guardar preferencias] [Aceptar todas] [Rechazar no necesarias]

---

**NOTA IMPORTANTE**: Este documento es un **borrador genérico**. Debe ser **revisado y adaptado** a tu implementación técnica real (qué scripts cargas, qué CMP usas, configuración exacta de GA4, etc.) y **validado por asesor legal** antes de publicación.

**No constituye asesoramiento legal profesional.**
