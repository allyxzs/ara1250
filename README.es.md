<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1250" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1250" width="120"></p>

# ARA 1250 — Gestor de Precios

**Una pared de etiquetas de precio neón que organiza tu proceso e indicadores de precios — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1250/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1250 · Gestor de Precios organiza procesos e indicadores de precios (familia ARA 12xx) a partir de números que tú aportas: para cada producto calcula el margen neto actual (tras los porcentajes de impuesto/comisión indicados), el markup, el precio sugerido para el margen objetivo — `costo / (1 − objetivo − impuesto − comisión)` —, la diferencia frente al precio del competidor, un estado (por debajo de la meta / saludable / premium), ingresos, beneficio bruto y el potencial de reprecio de los productos bajo la meta al precio sugerido. Los indicadores muestran el margen medio, cuántos productos están bajo la meta y el ticket medio, y cada producto trae las etapas del proceso de fijación de precios (costo → margen → competidor → aprobación → publicación) derivadas de los datos.

- Pared de etiquetas de precio neón rotadas (con agujero y cordón); haz clic en una etiqueta para ampliarla con sus indicadores y etapas
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, solo biblioteca estándar de Python, cero dependencias

## Interfaz

![ARA 1250](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Ejemplo real de la demo

```text
$ ./bin/ara1250 demo --lang es
ARA 1250 — Gestor de Precios (demo, 2026-12-17)
- Aurora Lamp      LMP-01     89.90 → sugerido    76.36  margen  38.28%  healthy
- Breeze Fan       FAN-02    119.00 → sugerido   123.64  margen  27.86%  below-target
- Cedar Shelf      SHF-03    210.00 → sugerido   172.73  margen  39.76%  healthy
- Delta Mug        MUG-04     24.90 → sugerido    14.55  margen  52.87%  premium
- Echo Speaker     SPK-05     99.90 → sugerido   100.00  margen  29.94%  below-target
- Fable Notebook   NTB-06     14.90 → sugerido    11.82  margen  41.38%  premium
margen medio 38.4% · por debajo de la meta 2/6 · ticket medio 38.95 · potencial de reprecio +352.83
```

La demo es determinista, sin conexión y ficticia (fecha de referencia fija 2026-12-17; margen objetivo 30%, impuesto 12%, comisión 3%). La CLI también habla inglés y portugués: `./bin/ara1250 demo --lang pt`.

## Cómo ejecutar

```bash
make demo        # demo determinista
./bin/ara1250 prices exemplo/precos.json
make grafico     # regenera assets/grafico.svg
make serve       # http://127.0.0.1:12500
./bin/ara1250 --version
```

JSON de entrada: `{products:[{name, sku, cost, currentPrice, competitorPrice?, unitsSold, category}], targetMarginPct, taxPct, feePct}`. La validación es explícita — por ejemplo, `targetMarginPct + taxPct + feePct >= 100%` se rechaza, porque ningún precio alcanza ese margen.

## API (solo local, 127.0.0.1:12500)

- `GET /api/health` → `{"ok": true, "agente": "ara1250", "porta": 12500}`
- `GET /api/demo` → el análisis de la demo en JSON
- `POST /api/prices` con el JSON de entrada anterior → análisis completo (indicadores por producto, etapas del proceso, indicadores generales, totales por categoría)

## Pruebas

```bash
make test    # unittest: núcleo, servidor/API, i18n (EN/PT/ES)
make check   # pruebas + diff del gráfico + demo + ejemplo
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:12500`, sin red externa, sin CDN y sin telemetría, y tus datos de precios nunca salen de tu máquina.

## Límites honestos

Esta herramienta solo organiza números que tú aportas. **NO es asesoramiento de precios/financiero ni recomendación comercial**; no conoce tu mercado, la demanda, los impuestos reales ni la ley. El precio sugerido es aritmética pura a partir de tus porcentajes de objetivo, impuesto y comisión — decidir precios reales, impuestos y estrategia comercial te corresponde a ti y a profesionales cualificados.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Véase [LICENSE](LICENSE).
