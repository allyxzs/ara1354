<p align="center"><img src="assets/demo.gif" alt="ARA1354 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA1354 logo" width="120"></p>

# ARA 1354 — Taller de Danza

**Una mesa de ensayo para proyectos nuevos de danza — fases, elenco, horas y presupuesto desde un tema.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1354/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1354 convierte un brief de proyecto (tema, bailarines, minutos, nivel, semanas, sesiones por semana, objetos escénicos) en un plan de creación: fases explorar/construir/pulir con conteo de sesiones, reparto del elenco (protagonistas, solistas, cuerpo de baile), horas totales de ensayo y un primer presupuesto transparente (estudio, vestuario, objetos), con avisos para cronogramas ajustados o elencos demasiado grandes.

- Fases en mesa de ensayo, filas rayadas por semana
- Reparto del elenco, horas de ensayo y presupuesto estimado por partida
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1354 — Taller de Danza](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. (Python, solo biblioteca estándar)

```bash
./bin/ara1354 demo
./bin/ara1354 plan exemplo/projeto.json
./bin/ara1354 grafico assets/grafico.svg
./bin/ara1354 serve   # http://127.0.0.1:13540
make check
```

## Demo determinista

```text
ARA 1354 — Dance Atelier (demo, 2026-12-17)
Tide and Ribbon (intermediate) · 12 dancers · 25 min
- Explore   6 sessions · 2.0 weeks
- Build    12 sessions · 4.0 weeks
- Polish    6 sessions · 2.0 weeks
casting leads=2 soloists=3 ensemble=7
24 sessions · 36 h · budget 2210 (studio 1440 + costumes 720 + props 50)
```

## Ejemplo de entrada

Datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Mira [`exemplo/`](exemplo/)

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | interfaz web trilingüe |
| GET | `/api/health` | `{"ok":true,"agente":"ara1354","porta":13540}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/plan` | analiza tu JSON de entrada |

## Pruebas

```bash
make check
```

Pruebas unitarias/de integración, verificación trilingüe (mismas claves i18n en EN/PT/ES, README enlazados), diff del gráfico determinista y demo en copia limpia.

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin llamadas de red, sin CDN, sin telemetría, sin cuentas. Tu entrada nunca sale de esta máquina.

## Límites honestos

Las cifras del presupuesto son estimaciones simples en unidades (estudio 40/hora, vestuario 60/bailarín, objeto 25 cada uno) para empezar la conversación — no son cotizaciones. Planifica el proceso; no coreografía ni sustituye dirección artística, producción o captación de fondos.

## Licencia

MIT © 2026 allyxzs
