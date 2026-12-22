# H01 — resultado objetivo y decisión provisional

Run privado 51049656340, job 157618911999, solicitud d0764e5ac1499b41905af0fc00291b0ea20b1321. Cuatro entregas válidas, 24/24 endpoints, cuatro controles de prefijo aprobados. Orden prefijado C00,H01; H01,C00. Resultados de logs, no reproducción independiente de checkpoints.

```json
[
  {
    "block": 1,
    "arm": "C00",
    "rid": "c866ba4ab50edafcd1cce0a1",
    "checkpoint": "5de8720913dc6fb95dd1003300233944398c12d6",
    "calls": 16,
    "continuations": 3,
    "tokens": 92731,
    "cost_units": 129401,
    "quality": 0.9043337099693686,
    "baseline": 0.9026264486402944,
    "valid": 6,
    "prefix": 0
  },
  {
    "block": 1,
    "arm": "H01",
    "rid": "16c589db200c60538a54facb",
    "checkpoint": "03279db719809179114817f181609e7dc9ec808c",
    "calls": 16,
    "continuations": 3,
    "tokens": 101385,
    "cost_units": 146315,
    "quality": 0.9026264486402944,
    "baseline": 0.9026264486402944,
    "valid": 6,
    "prefix": 5.551115123125783e-17
  },
  {
    "block": 2,
    "arm": "H01",
    "rid": "4e6bfc765f9b277b4a24c9a3",
    "checkpoint": "12df40de1cb036af6437e1744a0c33e0a73b9764",
    "calls": 15,
    "continuations": 3,
    "tokens": 87227,
    "cost_units": 122867,
    "quality": 0.06120626396200065,
    "baseline": 0.8963257837313859,
    "valid": 6,
    "prefix": 0
  },
  {
    "block": 2,
    "arm": "C00",
    "rid": "9f1dde554b11ced671f20665",
    "checkpoint": "f68d801cbecae34b691dcab07cf7e292c10c78a1",
    "calls": 17,
    "continuations": 4,
    "tokens": 102109,
    "cost_units": 140279,
    "quality": 0.8944089860971779,
    "baseline": 0.8963257837313859,
    "valid": 6,
    "prefix": 0
  }
]
```

64 llamadas, 383452 tokens, 538862 unidades, USD 0.1347155 nominal. H01 falla guardas de calidad en bloque 2; no promoción independientemente de K. Bloque 1 conserva baseline, bloque 2 abandona interacciones útiles por Ridge de 10 retardos; no atribuir causalidad general al tratamiento. K y errores requieren revisión de trazas; no adjudicados aquí. Exposición: tres continuaciones por H01, cumplimiento textual pendiente. Dos pares de una familia, sin control activo. Evaluación de informes no independiente. No repetir campaña. Próximo: revisar evidencia de proceso y decidir admisibilidad de hipótesis restantes con saldo reconciliado.
