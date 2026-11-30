# Diagramas — AgroClima AI (AIIA v1.2)

Fuentes editables (Mermaid, `.mmd`) y renders (`.svg` para el sitio y el informe
Markdown, `.png` para el documento Word). Los labels están en español, coherentes
con el idioma del informe. Ningún diagrama representa una operación como
implementada salvo que el caso de estudio la evidencie; las etapas no documentadas
se señalan explícitamente (etiquetas "NO documentada/o").

| Figura | Fuente editable | Render | Sección del informe | Contenido |
|---|---|---|---|---|
| Figura 1 | [`conceptual-data-map.mmd`](conceptual-data-map.mmd) | [SVG](conceptual-data-map.svg) · [PNG](conceptual-data-map.png) | C.1 | Mapa conceptual de datos y responsabilidades (layout vertical: bandas apiladas de arriba abajo — titulares, fuentes externas, Ministerio, aliados y capa de datos, modelo y salidas, destinatarios). Incluye: titular de la información, responsable del tratamiento (Ministerio), posible encargado (empresa tecnológica), custodio (universidad), fuentes externas, datos de entrenamiento vs. entrada de usuario vs. salida generada, y flujo de uso secundario no documentado (aseguradoras, bancos, compradores) |
| Figura 2 | [`personal-data-flow.mmd`](personal-data-flow.mmd) | [SVG](personal-data-flow.svg) · [PNG](personal-data-flow.png) | C.2 | Ciclo de vida de los datos personales en 10 etapas: interacción, recolección, transmisión, procesamiento, almacenamiento, procesamiento por el modelo, generación de la respuesta, entrega, registro y monitoreo, retención/corrección/supresión; límites organizacionales y servicios externos |
| Figura 3 | [`additional-diagrams/risk-treatment-map.mmd`](additional-diagrams/risk-treatment-map.mmd) | [SVG](risk-treatment-map.svg) · [PNG](risk-treatment-map.png) | D.4, Anexo A | Mapa de tratamiento de riesgos: riesgo inherente por nivel, decisión (evitar / reducir / aceptar) y grupos de salvaguardas (G.1–G.4) |
| Figura 4 | [`additional-diagrams/aiaa-lifecycle.mmd`](additional-diagrams/aiaa-lifecycle.mmd) | [SVG](aiaa-lifecycle.svg) · [PNG](aiaa-lifecycle.png) | H, Anexo A | Ciclo de evaluación y gobernanza propuesto: fases 1–6, condiciones de la decisión, desencadenadores de reevaluación |

## Re-renderizado

Los renders se generan con [mermaid-cli](https://mermaid.js.org/tools/mermaid-cli/index.html):

```bash
cd docs/diagrams
npx -y @mermaid-js/mermaid-cli@10.9.1 -i conceptual-data-map.mmd -o conceptual-data-map.svg -b white
npx -y @mermaid-js/mermaid-cli@10.9.1 -i conceptual-data-map.mmd -o conceptual-data-map.png -b white -s 2
# repetir para: personal-data-flow, additional-diagrams/risk-treatment-map, additional-diagrams/aiaa-lifecycle
```

Los últimos renders se verificaron el 25 de noviembre de 2026: las cuatro
fuentes compilan sin errores y los labels esperados están presentes en los SVG.
Nota: la Figura 1 se reorganizó a layout vertical (relación h/w ≈ 1,1) para
mejorar la legibilidad en el documento Word; el apilamiento vertical se logra
con enlaces invisibles (`~~~`) marcados en la fuente.

## Convenciones visuales

- `classDef responsable` (azul): responsable del tratamiento.
- `classDef externo` (gris, borde punteado): terceros o servicios externos.
- `classDef incierto` / `riesgo` (rojo, borde punteado): etapas no documentadas o flujos de riesgo.
- Líneas punteadas (`.->`): flujos no documentados o sin base legal (usos secundarios, auditoría).
