<p align="center"><img src="assets/demo.gif" alt="ARA1354 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA1354 logo" width="120"></p>

# ARA 1354 — Ateliê de Dança

**Uma mesa de ensaio para projetos novos de dança — fases, elenco, horas e orçamento a partir de um tema.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1354/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1354 transforma um briefing de projeto (tema, bailarinos, minutos, nível, semanas, sessões por semana, objetos cênicos) em plano de criação: fases explorar/construir/lapidar com contagem de sessões, divisão de elenco (protagonistas, solistas, corpo de baile), horas totais de ensaio e um primeiro orçamento transparente (estúdio, figurino, objetos), com avisos para cronograma apertado ou elenco grande demais.

- Fases em mesa de ensaio, linhas listradas por semana
- Divisão de elenco, horas de ensaio e orçamento estimado item a item
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código

## Interface

![ARA 1354 — Ateliê de Dança](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. (Python, só biblioteca padrão)

```bash
./bin/ara1354 demo
./bin/ara1354 plan exemplo/projeto.json
./bin/ara1354 grafico assets/grafico.svg
./bin/ara1354 serve   # http://127.0.0.1:13540
make check
```

## Demo determinística

```text
ARA 1354 — Dance Atelier (demo, 2026-12-17)
Tide and Ribbon (intermediate) · 12 dancers · 25 min
- Explore   6 sessions · 2.0 weeks
- Build    12 sessions · 4.0 weeks
- Polish    6 sessions · 2.0 weeks
casting leads=2 soloists=3 ensemble=7
24 sessions · 36 h · budget 2210 (studio 1440 + costumes 720 + props 50)
```

## Exemplo de entrada

Dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Veja [`exemplo/`](exemplo/)

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | interface web trilíngue |
| GET | `/api/health` | `{"ok":true,"agente":"ara1354","porta":13540}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/plan` | analisa seu JSON de entrada |

## Testes

```bash
make check
```

Testes unitários/de integração, conferência trilíngue (mesmas chaves i18n em EN/PT/ES, READMEs linkados), diff do gráfico determinístico e demo em cópia limpa.

## Privacidade

Roda só em `127.0.0.1`, sem chamadas de rede, sem CDN, sem telemetria, sem contas. Sua entrada nunca sai desta máquina.

## Limites honestos

Os valores do orçamento são estimativas simples em unidades (estúdio 40/hora, figurino 60/bailarino, objeto 25 cada) para começar a conversa — não são cotações. Ele planeja o processo; não coreografa nem substitui direção artística, produção ou captação.

## Licença

MIT © 2026 allyxzs
