---
title: "Clase 18: Diferenciación Conceptual III (Arrow-Pratt y Prima)"
course: "microeconomia-ii"
order: 22
classType: "clase"
description: "Diferenciación rigurosa entre aversión absoluta y relativa al riesgo, familias CARA y CRRA, equivalente cierto y prima de riesgo."
math: true
interactive: true
unit: "Unidad 5: Elección bajo Riesgo"
bloom: [entender, aplicar, analizar]
conceptos: ["Aversión absoluta", "Aversión relativa", "Equivalente cierto"]
---

## Por qué `$U''(W)$` sola no sirve para medir la aversión al riesgo

> **Conexión previa:** En la [Clase 17](/cursos/microeconomia-ii/microeconomia-ii-21-clase-17-riesgo-vnm-jensen "Recorderis: Clase 17: Loterías, Utilidad Esperada VNM y Jensen") establecimos que un agente es averso al riesgo cuando `$U''(W) < 0$`. Sin embargo, si multiplicamos la función de utilidad por `$100$`, la segunda derivada se multiplica por `$100$` sin que el comportamiento del agente cambie en lo más mínimo. Necesitamos medidas invariantes ante transformaciones lineales positivas.

Kenneth Arrow y John Pratt resolvieron este problema definiendo dos coeficientes de aversión al riesgo que dividen por `$U'(W)$` para cancelar cualquier factor de escala arbitrario (Mas-Colell, Whinston y Green, 1995):

| Medida de Arrow-Pratt | Fórmula | Qué mide económicamente | Invariante ante |
| :--- | :--- | :--- | :--- |
| **Aversión Absoluta `$(\gamma_A(W))$`** | `$-U''(W) / U'(W)$` | Tolerancia ante riesgos de **monto fijo** (ej. perder `$\$100$`, respectivamente) | Escala de `$U$` (depende de unidades de `$W$`, respectivamente) |
| **Aversión Relativa `$(\gamma_R(W))$`** | `$-W U''(W) / U'(W)$` | Tolerancia ante riesgos **proporcionales** (ej. perder `$10\%$` de `$W$`, respectivamente) | Escala de `$U$` y unidades monetarias |

> **Intuición económica:** Imagina dos decisiones distintas cuando tu riqueza sube de `$10$` millones a `$100$` millones: primero, si dudas en apostar `$\$50.000$` fijos (esa actitud depende de `$\gamma_A(W)$`, que normalmente decrece con la riqueza: DARA); segundo, si dudas en invertir el `$20\%$` de toda tu riqueza en acciones riesgosas (esa actitud depende de `$\gamma_R(W)$`, que suele ser aproximadamente constante: CRRA).

## Deducción paso a paso: CARA frente a CRRA

1. **Familia CARA (Aversión Absoluta Constante):** `$U(W) = -e^{-a W}$` con `$a > 0$`.
   Calculamos sus dos primeras derivadas:
   `
   $$
   U'(W) = a e^{-a W} > 0, \qquad U''(W) = -a^2 e^{-a W} < 0
   $$
`
   Dividiendo:
   `
$$
\gamma_A(W) = -\frac{-a^2 e^{-a W}}{a e^{-a W}} = a \text{ (constante)}, \qquad \gamma_R(W) = a W \text{ (creciente)}
$$
`
   Bajo CARA, el monto óptimo en dólares invertido en activos riesgosos es independiente de la riqueza inicial `$W$`.

2. **Familia CRRA (Aversión Relativa Constante):** `$U(W) = \frac{W^{1-\rho}}{1-\rho}$` para `$\rho \neq 1$` (y `$U(W) = \ln W$` cuando `$\rho = 1$`, respectivamente).
   Derivamos paso a paso:
   `
   $$
   U'(W) = W^{-\rho} > 0, \qquad U''(W) = -\rho W^{-\rho - 1} < 0
   $$
`
   Calculamos ambos coeficientes de Arrow-Pratt:
   `
$$
\gamma_A(W) = -\frac{-\rho W^{-\rho-1}}{W^{-\rho}} = \frac{\rho}{W} \text{ (decreciente: DARA)}, \qquad \gamma_R(W) = W \cdot \frac{\rho}{W} = \rho \text{ (constante)}
$$
`
   Bajo CRRA, la **proporción** de la riqueza invertida en activos riesgosos permanece constante a medida que crece el patrimonio.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/aversion-riesgo-comparada-light.svg" alt="Comparación de concavidad y aversión absoluta Arrow-Pratt: mayor concavidad implica menor equivalente cierto." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/aversion-riesgo-comparada-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Comparación de concavidad y aversión absoluta Arrow-Pratt: mayor concavidad implica menor equivalente cierto.</figcaption>
</figure>

## Equivalente cierto `$C(f, U)$` y prima de riesgo `$\Pi$`

Para traducir la aversión al riesgo en pesos concretos definimos dos cantidades que el estudiante no debe confundir:

- **Equivalente cierto `$(C(f, U))$`:** Es la cantidad de dinero **segura** que entrega exactamente la misma utilidad que la lotería riesgosa `$f$`:
  `
  $$
  U(C) = E[U(W)] \implies C(f, U) = U^{-1}\left(E[U(W)]\right)
  $$
`
- **Prima de riesgo `$(\Pi)$`:** Es la diferencia entre el valor esperado de la lotería y su equivalente cierto:
  `
  $$
  \Pi = E[W] - C(f, U)
  $$
`
  Representa la cantidad máxima de dinero que el agente está dispuesto a sacrificar (o pagar por encima de la pérdida esperada) para eliminar por completo la incertidumbre.

Retomando el ejemplo de la [Clase 17](/cursos/microeconomia-ii/microeconomia-ii-21-clase-17-riesgo-vnm-jensen "Recorderis: Clase 17: Loterías, Utilidad Esperada VNM y Jensen") (como `$W_1 = 16, W_2 = 100, p = 0.5$` y `$U(W) = \sqrt{W}$`, donde `$\rho = 0.5$`, respectivamente): como `$E[U(W)] = 7.00$`, invertimos `$U(C) = \sqrt{C} = 7.00 \implies C = 49$`. Como `$E[W] = 58$`, la prima de riesgo es `$\Pi = 58 - 49 = 9$`. El agente está dispuesto a aceptar `$49$` seguros (renunciando a `$9$` de esperanza matemática) antes que enfrentar la lotería.

> **Espacio para gráfica 1:** Varía `$\gamma_R$` en el laboratorio interactivo y observa cómo al aumentar la aversión relativa al riesgo, el equivalente cierto `$C$` cae hacia `$W_1$` y la prima de riesgo `$\Pi$` se expande.

<eco-lab model="micro2-riesgo-jensen" layout="3"></eco-lab>

> **Error común:** Calcular el equivalente cierto como `$U(E[W])$` o confundir la prima de riesgo `$\Pi$` con la diferencia de utilidades `$U(E[W]) - E[U(W)]$`. Recuerda que `$C$` y `$\Pi$` se miden en **unidades monetarias (pesos)** sobre el eje horizontal, no en útiles sobre el eje vertical.

> **Siguiente paso:** En la [Clase 19](/cursos/microeconomia-ii/microeconomia-ii-23-clase-19-seguros-capm-paradojas "Recorderis: Clase 19: Seguros, Administración del Riesgo, CAPM y Paradojas") aplicaremos estas medidas al mercado de seguros, la administración del riesgo, el modelo media-varianza (CAPM) y las paradojas empíricas de Allais y Ellsberg.

## Mini-glosario

**Equivalente cierto:** Monto monetario libre de riesgo que produce la misma utilidad esperada que una lotería.

**Utilidad:** Función cardinal cuyas derivadas primera y segunda determinan las tasas de Arrow-Pratt `$\gamma_A$` y `$\gamma_R$`.

## Referencias

Mas-Colell, A., Whinston, M. D. y Green, J. R. (1995). *Microeconomic Theory*. Oxford University Press.

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.
