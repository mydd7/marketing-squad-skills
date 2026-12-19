![Marketing Squad Skills, 13 especialistas de marketing para tu agente de IA](assets/banner-es.png)

[![licencia MIT](https://img.shields.io/badge/licencia-MIT-0065FF)](LICENSE)
[![validate passing](https://github.com/varela2926/marketing-squad-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/varela2926/marketing-squad-skills/actions/workflows/validate.yml)
[![release v0.2.0](https://img.shields.io/badge/release-v0.2.0-003399)](https://github.com/varela2926/marketing-squad-skills/releases/tag/v0.2.0)
[![skills 20](https://img.shields.io/badge/skills-20-0065FF)](#las-13-skills)

[English](README.md) · [Português](README.pt-BR.md) · **Español**

# Marketing Squad

**Marketing Squad Skills: 13 especialistas de marketing para tu agente de IA.**

Skills de marketing open source para agentes de IA, escritas en portugués
brasileño con adaptación nativa por mercado: Brasil, Estados Unidos, Reino
Unido, América Latina y España. La entrega sale en el idioma y la moneda de
tu mercado, con los canales que tu cliente sí usa, como WhatsApp Business en
América Latina o el correo y la búsqueda en España, nunca el mismo texto
traducido palabra por palabra. Cada skill es un método de trabajo completo:
cuándo usarla, qué datos pedir, el método paso a paso, los entregables y la
lista de lo que nunca se debe prometer. La versión 0.2 suma un gerente que
coordina al equipo, un núcleo único de precisión y un paquete de economía de
contexto, para que el agente cargue solo lo que la tarea necesita y nunca
pierda el hilo del proyecto.

Mantenido por Alexandre Varela. Licencia MIT.

## Por qué existe

La mayoría de los prompts de marketing produce texto genérico. Estas skills
producen trabajo con frontera: solo prueba real, ningún número inventado,
ninguna promesa de ingresos, aprobación humana antes de publicar, enviar o
gastar un peso o un euro. Están hechas para negocios pequeños, creadores y
agencias que usan un agente de IA como socio de trabajo y necesitan actuar
sobre el resultado con seguridad.

## Las 13 skills

| Skill | Área | Qué hace |
|---|---|---|
| [estrategia-marketing](skills/estrategia-marketing/SKILL.md) | Estrategia de marketing | Posicionamiento, público, oferta y plan de 30 días |
| [copy-conversao](skills/copy-conversao/SKILL.md) | Copy de conversión | Páginas, anuncios y correo con prueba y objeciones resueltas |
| [funis-cro](skills/funis-cro/SKILL.md) | Embudos y CRO | Camino a la compra, fricción fuera, pruebas con hipótesis |
| [midia-paga-meta-google](skills/midia-paga-meta-google/SKILL.md) | Publicidad pagada, Meta y Google | Campañas planeadas en papel antes de gastar presupuesto |
| [social-media-calendario](skills/social-media-calendario/SKILL.md) | Calendario de redes sociales | Contenido con intención, ganchos y reutilización |
| [video-roteiro-curto](skills/video-roteiro-curto/SKILL.md) | Guiones de video corto | Gancho, texto en pantalla y grabación por lotes |
| [email-crm](skills/email-crm/SKILL.md) | Correo y CRM | Secuencias, segmentos y frecuencia sin quemar la lista |
| [seo-conteudo](skills/seo-conteudo/SKILL.md) | SEO de contenidos | Intención de búsqueda, mapa de temas y páginas que sí se leen |
| [analytics-dados](skills/analytics-dados/SKILL.md) | Analítica y datos | Plan de medición, lectura semanal y decisiones registradas |
| [vendas-prospeccao](skills/vendas-prospeccao/SKILL.md) | Ventas y prospección | Contacto respetuoso, reuniones y propuestas sin presión |
| [atendimento-cliente](skills/atendimento-cliente/SKILL.md) | Atención al cliente | Respuestas humanas, bienvenida y retención |
| [automacao-marketing](skills/automacao-marketing/SKILL.md) | Automatización de marketing | Disparador, condición, acción y aprobación humana |
| [gestao-projetos-agencia](skills/gestao-projetos-agencia/SKILL.md) | Operación de proyectos | Tareas, plazos, aprobaciones y entrega sin caos |

Cada carpeta de skill contiene `SKILL.md` (el método), `skill.yaml`
(metadatos que lee el gerente) y `examples/teste-simulado.md` (una prueba
simulada resuelta con un negocio ficticio, que se carga solo cuando se pide
un ejemplo).

## El gerente, el núcleo de precisión y la economía de contexto

La versión 0.2 suma tres capas al equipo:

1. **Gerente:** [squad-router](skills/squad-router/SKILL.md) lee solo los
   metadatos, elige por nombre las skills de la tarea, anticipa los próximos
   pasos, prepara el trabajo completo para aprobación y guarda el estado del
   proyecto en archivos markdown `.squad/`, que sobreviven entre
   conversaciones y agentes.
2. **Núcleo de precisión:** [core/precisao.md](core/precisao.md) guarda las
   7 reglas de toda entrega en un solo archivo: aprobación humana, sin
   promesa de resultados, número solo con fuente, tu brief manda sobre el
   estándar sin ganarle a la seguridad, sin acceso inventado a cuentas, dato
   de terceros al mínimo y hecho, hipótesis y opinión siempre separados.
3. **Economía de contexto:** `context-economy`, `context-compression` y
   `token-economy-output`, más las nuevas `context-budget`,
   `session-handoff` y `example-on-demand`. La economía nunca corta
   verificación, prueba, seguridad ni calidad, y nunca comprime el texto
   del cliente.

## Compatibilidad

Una sola fuente de verdad, punteros finos por herramienta. `AGENTS.md`
comanda al gerente, `CLAUDE.md` lo importa para Claude Code, `plugin.json`
empaqueta el proyecto para ChatGPT y Codex, y el formato abierto Agent
Skills cubre Grok, Antigravity, Copilot y agentes compatibles. La
instalación paso a paso por herramienta, con el límite honesto del chat web
sin acceso a archivos, está en
[docs/compatibilidade.md](docs/compatibilidade.md) (en portugués).

## Cómo usar

1. Instala para tu herramienta siguiendo
   [docs/compatibilidade.md](docs/compatibilidade.md), o copia las carpetas
   de skills que quieras a la carpeta de skills de tu agente.
2. Empieza por el gerente: pide la tarea en palabras simples, por ejemplo:
   "Arma mi posicionamiento y un plan de 30 días. Todavía no tengo clientes
   ni testimonios."
3. El gerente elige las skills, sigue el método, marca como hipótesis lo que
   aún no tiene prueba y prepara el trabajo para tu aprobación antes de que
   salga cualquier cosa. El estado del proyecto vive en markdown `.squad/`,
   con plantillas incluidas en la skill del gerente.

Más detalle en [docs/how-to-use.md](docs/how-to-use.md) (en inglés) y
[docs/como-usar.md](docs/como-usar.md) (en portugués).

## Control de calidad

Corre el validador antes de abrir un pull request:

```bash
python3 tools/validate_skills.py
```

Revisa el frontmatter contra el estándar abierto, el presupuesto de tokens
por skill, reglas de precisión duplicadas fuera del núcleo, enlaces internos
rotos, el límite de tamaño de AGENTS.md y la validez de plugin.json.

## Contribuir

Las contribuciones que mejoran el método son bienvenidas: un ejemplo
probado, una edición nativa en español o inglés, una corrección con
evidencia o una revisión nueva en el validador. Lee
[CONTRIBUTING.md](CONTRIBUTING.md) primero. Toda contribución pasa por
revisión de sustancia. Los pull requests triviales o automatizados se
cierran.

## Licencia

MIT. Ver [LICENSE](LICENSE).
