<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1250" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1250" width="120"></p>

# ARA 1250 — Gestor de Preços

**Uma parede de etiquetas de preço neon que organiza seu processo e indicadores de preços — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1250/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1250 · Gestor de Preços organiza processos e indicadores de preços (família ARA 12xx) a partir de números fornecidos por você: para cada produto, calcula a margem líquida atual (após os percentuais de imposto/taxa informados), o markup, o preço sugerido para a margem-alvo — `custo / (1 − alvo − imposto − taxa)` —, a diferença vs preço do concorrente, um status (abaixo da meta / saudável / prêmio), receita, lucro bruto e o potencial de reprecificar os produtos abaixo da meta para o preço sugerido. Os indicadores mostram margem média, quantos produtos estão abaixo da meta e o ticket médio, e cada produto traz as etapas do processo de precificação (custo → margem → concorrente → aprovação → publicação) derivadas dos dados.

- Parede de etiquetas de preço neon rotacionadas (com furo e cordão); clique numa etiqueta para ampliá-la com indicadores e etapas
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, só biblioteca padrão do Python, zero dependências

## Interface

![ARA 1250](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Exemplo real da demo

```text
$ ./bin/ara1250 demo --lang pt
ARA 1250 — Gestor de Preços (demo, 2026-12-17)
- Aurora Lamp      LMP-01     89.90 → sugerido    76.36  margem  38.28%  healthy
- Breeze Fan       FAN-02    119.00 → sugerido   123.64  margem  27.86%  below-target
- Cedar Shelf      SHF-03    210.00 → sugerido   172.73  margem  39.76%  healthy
- Delta Mug        MUG-04     24.90 → sugerido    14.55  margem  52.87%  premium
- Echo Speaker     SPK-05     99.90 → sugerido   100.00  margem  29.94%  below-target
- Fable Notebook   NTB-06     14.90 → sugerido    11.82  margem  41.38%  premium
margem média 38.4% · abaixo da meta 2/6 · ticket médio 38.95 · potencial de reprecificação +352.83
```

A demo é determinística, offline e fictícia (data de referência fixa 2026-12-17; margem-alvo 30%, imposto 12%, taxa 3%). A CLI também fala inglês e espanhol: `./bin/ara1250 demo --lang es`.

## Como rodar

```bash
make demo        # demo determinística
./bin/ara1250 prices exemplo/precos.json
make grafico     # regenera assets/grafico.svg
make serve       # http://127.0.0.1:12500
./bin/ara1250 --version
```

JSON de entrada: `{products:[{name, sku, cost, currentPrice, competitorPrice?, unitsSold, category}], targetMarginPct, taxPct, feePct}`. A validação é explícita — por exemplo, `targetMarginPct + taxPct + feePct >= 100%` é rejeitado, pois nenhum preço alcança essa margem.

## API (só local, 127.0.0.1:12500)

- `GET /api/health` → `{"ok": true, "agente": "ara1250", "porta": 12500}`
- `GET /api/demo` → a análise da demo em JSON
- `POST /api/prices` com o JSON de entrada acima → análise completa (indicadores por produto, etapas do processo, indicadores gerais, totais por categoria)

## Testes

```bash
make test    # unittest: núcleo, servidor/API, i18n (EN/PT/ES)
make check   # testes + diff do gráfico + demo + exemplo
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:12500`, sem rede externa, sem CDN e sem telemetria, e seus dados de preços nunca saem da sua máquina.

## Limites honestos

Esta ferramenta só organiza números fornecidos por você. **NÃO é aconselhamento de preços/financeiro nem recomendação comercial**; não conhece seu mercado, demanda, impostos reais nem a lei. O preço sugerido é aritmética pura a partir dos seus percentuais de alvo, imposto e taxa — decidir preços reais, impostos e estratégia comercial cabe a você e a profissionais qualificados.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
