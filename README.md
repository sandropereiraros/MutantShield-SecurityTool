# MutantShield

**Defensa proactiva basada en *deception*, detección temprana y trazabilidad forense para entornos sensibles.**

MutantShield es una herramienta de ciberseguridad desarrollada en Python enfocada en detectar y alertar sobre reconocimiento temprano, escaneo o actividad maliciosa antes de que un incidente escale. Está diseñada para ofrecer una capa de defensa ligera y observable, orientada a **PYMEs**, **profesionales independientes** y **usuarios con información sensible** que necesitan proteger sus equipos y datos sin asumir de entrada el peso ni los costos de las soluciones corporativas tradicionales.

> **Estado actual del proyecto:** Prototipo avanzado técnicamente validado en laboratorio bajo la *release* **`2.16.2.2`**, con regresión aprobada (`252/252` pruebas), validación de *runtime*, C2 multi-tenant, trazabilidad forense, IRE (`LAB_VALIDATED`), CTI en modo *enrich-only* y prueba continua de estabilidad de `24.06 horas` (`0` *crashes* y `0` reinicios inesperados del agente). La distribución pública final, la firma de código productiva y el despliegue a gran escala corresponden a etapas posteriores de evolución e infraestructura.

---

## ¿Qué problema soluciona?

Quienes administran información sensible —desde pequeñas y medianas empresas hasta usuarios que manejan documentos, cuentas, clientes o datos críticos— suelen enfrentarse a dos escenarios limitados:

1. **Herramientas tradicionales puramente reactivas:** Muchos enfoques convencionales dependen de detectar amenazas cuando ya están ejecutándose o de escaneos constantes que consumen recursos y generan ruido, lo que puede llegar tarde frente a reconocimiento o intrusión silenciosa.
2. **Soluciones empresariales pesadas o costosas:** Las plataformas corporativas de seguridad suelen requerir presupuestos altos, administración compleja, infraestructura continua y licenciamientos difíciles de sostener para una PYME o un usuario individual.

**MutantShield** busca cerrar esa brecha ofreciendo un enfoque proactivo apoyado en señales de *deception*, detección temprana, notificaciones oportunas, registro forense claro y una versión accesible/gratuita para facilitar la adopción inicial.

---

## Capacidades y enfoque de arquitectura

- **Deception y detección temprana:** Uso de elementos señuelo (*honeyfiles* y bóvedas señuelo) para detectar interacción no autorizada o intentos de acceso a información sensible con mayor señal y menor ruido.
- **Alertas y notificaciones multicanal:** Envío de avisos a distintos medios digitales configurados al detectar escaneos, intentos de vulneración o eventos relevantes, para reaccionar a tiempo sin depender de revisar manualmente el equipo todo el día.
- **Resiliencia del agente y operación controlada:** Diseño orientado a mantener estabilidad, control de estados y operación consistente incluso ante intermitencias o desconexiones de red.
- **Aislamiento multi-tenant y manejo de *outbox*:** Separación estricta entre *tenants* (sin fugas de datos ni ejecución cruzada) y cola con reintentos/recuperación para preservar la entrega de eventos.
- **Evidencia forense y trazabilidad:** Registro de *timeline*, estados `PRE/POST` y reportes estructurados para auditar qué ocurrió y reconstruir el evento.
- **IRE y CTI con controles de seguridad:** Motor de respuesta a incidentes (*Incident Response Engine*) validado en laboratorio manteniendo el modo seguro por defecto, e inteligencia de amenazas (*CTI*) operando en modo *enrich-only* (enriquecimiento de contexto sin bloqueos automáticos no autorizados).

---

## Casos de uso prácticos

- **Carpetas sensibles en PYMEs:** Colocación de archivos señuelo (*honeyfiles*) junto a carpetas de facturación, nóminas, contratos o bases de clientes para detectar escaneos, exploración interna o acceso indebido antes de que ocurra una filtración.
- **Avisos rápidos en medios digitales:** Recepción de alertas oportunas en los canales digitales definidos cuando se detecta un escaneo o posible vulneración, permitiendo actuar de inmediato.
- **Equipos de profesionales independientes:** Monitoreo ligero en equipos de trabajo que almacenan documentación confidencial, credenciales o propiedad intelectual.
- **Auditoría básica de incidentes:** Registro estructurado de eventos y estados para entender qué ocurrió, cuándo ocurrió y reconstruir la secuencia sin depender de herramientas corporativas complejas.

---

## Privacidad y alcance de comunicación

Si el canal de coordinación (C2) se reactiva en algún momento, la comunicación saliente del agente se limita estrictamente a **avisar que el servicio está activo y funcionando** (*heartbeat* / señal básica de disponibilidad).

- **Solo señal de estado activo:** El objetivo de esa comunicación es únicamente confirmar que el agente sigue vivo/operativo cuando el C2 está habilitado.
- **Sin envío de información del equipo ni del usuario:** MutantShield **no** recolecta, extrae ni envía información personal del usuario, archivos, credenciales, historial, documentos ni datos sensibles del equipo.
- **Control local:** La operación y los registros locales permanecen bajo control del entorno donde se ejecuta la herramienta.

---

## Evidencia de validación técnica (`Release 2.16.2.2`)

En las validaciones de laboratorio previas a la suspensión de la infraestructura remota:

- **Suite de regresiones:** `252/252` pruebas aprobadas (`0` fallos, `0` omitidas).
- **Prueba de estabilidad continua (24 h):** `24.06 horas` de operación continua (`23/09/2026` a `24/09/2026`), sin *crashes* ni reinicios inesperados del agente, manteniendo consumo de memoria acotado (`RAM max: 86.66 MB`, `RAM p95: 85.81 MB`).
- **Seguridad y aislamiento:** Sin fugas de datos ni ejecución *cross-tenant*, con *outbox* idempotente y sin fallas de entrega no recuperadas durante la ventana probada.

---

## ¿Por qué a gran escala un software así tiene un costo elevado?

Un prototipo o una edición gratuita/comunitaria puede ejecutarse con recursos modestos, pero operar este tipo de software a **gran escala** (cientos o miles de *endpoints*, entornos productivos continuos, clientes corporativos y cumplimiento normativo) implica costos reales importantes:

1. **Infraestructura cloud y disponibilidad 24/7:** Servidores C2, bases de datos, colas, pasarelas de notificación, almacenamiento de telemetría/evidencia forense, monitoreo, respaldos y transferencia de datos constante.
2. **Firma de código y distribución segura (OTA):** Certificados de firma de software (como Authenticode), canales de actualización automatizada, anillos *canary* y procesos de *rollback* para desplegar cambios sin interrumpir operaciones.
3. **Actualización continua frente a nuevas amenazas:** Mantenimiento de reglas, detección, fuentes de inteligencia y pruebas constantes ante nuevas técnicas de evasión.
4. **Soporte técnico, QA y validación en campo:** Pruebas de estrés, aseguramiento de calidad, atención a usuarios/clientes y tiempos de respuesta.

Por eso, ofrecer **MutantShield** de forma gratuita o accesible permite que PYMEs y usuarios con información sensible cuenten con una base de protección sin barreras económicas iniciales, mientras el escalamiento empresarial completo depende de financiar la infraestructura y operación continua.

---

## Descarga e instalación (Windows — Release `2.16.2.2`)

Si prefieres probar la compilación sin armar el entorno desde cero, consulta la sección **Releases** de este repositorio para la versión `V2.16.2.2`.

1. **Descarga el paquete** indicado en la nota de la versión `V2.16.2.2`.
2. **Verifica su integridad (`SHA-256`)** antes de ejecutarlo abriendo PowerShell en la carpeta de descarga:
   ```powershell
   Get-FileHash .\MutantShield-Setup-v2.16.2.2.exe -Algorithm SHA256
