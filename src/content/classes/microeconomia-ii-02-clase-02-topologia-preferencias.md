---
title: "Clase 02: Topología de Preferencias, Deseabilidad y Convexidad"
course: "microeconomia-ii"
order: 2
classType: "clase"
description: "Axiomas de racionalidad, monotonicidad, no saciabilidad local (LNS), convexidad estricta, continuidad y conjuntos de producción."
math: true
unit: "Unidad 1: Equilibrio General"
bloom: [entender, analizar]
conceptos: ["Monotonicidad", "Preferencias convexas", "Continuidad"]
---

## El espacio de consumo y los axiomas de racionalidad

> **Conexión previa:** En la [Clase 01](/cursos/microeconomia-ii/microeconomia-ii-01-clase-01-mano-invisible-supuestos "Recorderis: Clase 01: La Mano Invisible, Supuestos e Instituciones") identificamos los supuestos institucionales que requiere un mercado competitivo. Ahora entramos en la estructura matemática de los agentes: qué condiciones debe cumplir una relación de preferencias para que exista equilibrio general y sea eficiente en el sentido de Pareto.

Consideremos una economía con `$L$` bienes. Una cesta de consumo es un vector `$\mathbf{x} = (x_1, x_2, \dots, x_L) \in \mathbb{R}_+^L$`, donde cada componente `$x_j \ge 0$` indica la cantidad consumida del bien `$j$`. Las preferencias del consumidor `$i$` se describen mediante la relación binaria `$\succsim_i$` (al menos tan buena como), de la cual se derivan la preferencia estricta `$\succ_i$` y la indiferencia `$\sim_i$` (Mas-Colell, Whinston y Green, 1995).

La racionalidad exige dos axiomas básicos:

1. **Completitud:** Para todo par de cestas `$\mathbf{x}, \mathbf{y} \in \mathbb{R}_+^L$`, se cumple `$\mathbf{x} \succsim_i \mathbf{y}$`, o `$\mathbf{y} \succsim_i \mathbf{x}$`, o ambas. El consumidor nunca queda paralizado por falta de criterio de comparación.
2. **Transitividad:** Si `$\mathbf{x} \succsim_i \mathbf{y}$` y `$\mathbf{y} \succsim_i \mathbf{z}$`, entonces `$\mathbf{x} \succsim_i \mathbf{z}$`. Este axioma evita ciclos de elección que permitirían explotar al individuo como una bomba de dinero.

## Deseabilidad: monotonicidad frente a no saciabilidad local

Para demostrar teoremas de equilibrio y bienestar necesitamos asegurar que los consumidores no desperdician recursos y que siempre desean algo más en su vecindad. Sin embargo, no todas las condiciones de deseabilidad tienen la misma fuerza matemática.

1. **Monotonicidad fuerte (estricta):** Si `$\mathbf{x} \ge \mathbf{y}$` y `$\mathbf{x} \neq \mathbf{y}$` (es decir, `$\mathbf{x}$` tiene al menos la misma cantidad de cada bien y estrictamente más de al menos uno), entonces `$\mathbf{x} \succ_i \mathbf{y}$`. Esta condición excluye bienes neutrales y saciedad.
2. **Monotonicidad débil:** Si todos los componentes de `$\mathbf{x}$` superan estrictamente a los de `$\mathbf{y}$` (como `$x_j > y_j$` para todo `$j$`, respectivamente), entonces `$\mathbf{x} \succ_i \mathbf{y}$`. Bajo este supuesto, una función Leontief `$U(x_1, x_2) = \min\{x_1, x_2\}$` satisface monotonicidad débil, aunque no monotonicidad fuerte en los tramos planos.
3. **No saciabilidad local (LNS):** Para toda cesta `$\mathbf{x} \in \mathbb{R}_+^L$` y todo radio `$\epsilon > 0$`, existe alguna cesta `$\mathbf{y}$` en la bola abierta `$B_\epsilon(\mathbf{x})$` (es decir, `$\|\mathbf{y} - \mathbf{x}\| < \epsilon$`, respectivamente) tal que `$\mathbf{y} \succ_i \mathbf{x}$`.

> **Intuición económica:** La no saciabilidad local es el supuesto mínimo necesario para garantizar que el consumidor gaste todo su presupuesto `$(\mathbf{P} \cdot \mathbf{x}^* = M)$` y que las curvas de indiferencia no sean franjas gruesas. Si existiera una zona plana de indiferencia alrededor de una cesta, el individuo podría dejar dinero sin gastar sin perder bienestar, rompiendo el Primer Teorema del Bienestar y la Ley de Walras.

## Conjuntos de contorno y convexidad de las preferencias

Dada una cesta de referencia `$\bar{\mathbf{x}}$`, definimos el **conjunto contorno superior** (cestas al menos tan buenas como `$\bar{\mathbf{x}}$`, respectivamente) como:

$$
\begin{aligned}
UCS(\bar{\mathbf{x}}) = \{ \mathbf{x} \in \mathbb{R}_+^L : \mathbf{x} \succsim_i \bar{\mathbf{x}} \}
\end{aligned}
$$

Este conjunto es el corazón geométrico de la optimización del consumidor. Decimos que las preferencias son:

- **Convexas:** Para cualesquiera `$\mathbf{x}, \mathbf{y} \in UCS(\bar{\mathbf{x}})$` y cualquier escalar `$t \in [0, 1]$`, la combinación convexa `$t\mathbf{x} + (1-t)\mathbf{y}$` también pertenece a `$UCS(\bar{\mathbf{x}})$`. Geométricamente, las curvas de indiferencia no presentan concavidades hacia el origen y los promedios son al menos tan buenos como los extremos.
- **Estrictamente convexas:** Si `$\mathbf{x} \sim_i \mathbf{y}$` con `$\mathbf{x} \neq \mathbf{y}$` y `$t \in (0, 1)$`, entonces `$t\mathbf{x} + (1-t)\mathbf{y} \succ_i \mathbf{x}$`. Las cestas balanceadas son estrictamente preferidas a las cestas extremas, lo que garantiza soluciones únicas de tangencia frente a precios lineales.

> **Error común:** Confundir la convexidad del conjunto `$UCS(\bar{\mathbf{x}})$` con la convexidad de la función de utilidad `$U(\mathbf{x})$`. Una función Cobb-Douglas `$U(x_1, x_2) = x_1^{1/2} x_2^{1/2}$` es cóncava (no convexa como función), pero su conjunto contorno superior `$UCS(\bar{\mathbf{x}})$` es estrictamente convexo porque `$U$` es **cuasicóncava**. En microeconomía lo que importa para la unicidad del óptimo es la cuasiconcavidad de `$U$`, es decir, la convexidad del conjunto superior.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/axiomas-preferencias-light.svg" alt="Dos paneles: (a) bola épsilon de no saciabilidad local y (b) combinación convexa estricta entre dos cestas indiferentes." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/axiomas-preferencias-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Dos paneles: (a) bola épsilon de no saciabilidad local y (b) combinación convexa estricta entre dos cestas indiferentes.</figcaption>
</figure>

## Continuidad y existencia de función de utilidad

El axioma de **continuidad** exige que los conjuntos `$UCS(\bar{\mathbf{x}})$` y `$LCS(\bar{\mathbf{x}})$` sean conjuntos cerrados en `$\mathbb{R}_+^L$`. Intuitivamente, si una sucesión de cestas `$\mathbf{x}^n$` es al menos tan buena como `$\bar{\mathbf{x}}$` y converge a `$\mathbf{x}^*$`, entonces el límite `$\mathbf{x}^*$` no puede sufrir un salto brusco hacia abajo en la preferencia.

El Teorema de Debreu demuestra que si una relación de preferencias es completa, transitiva y continua, entonces puede representarse mediante una función de utilidad continua `$U: \mathbb{R}_+^L \to \mathbb{R}$`. Las preferencias lexicográficas violan la continuidad porque priorizan de forma absoluta el primer bien sin admitir compensaciones infinitesimales, por lo que no admiten representación mediante utilidad continua.

## Conjuntos de producción y convexidad tecnológica

En el lado de la oferta, cada empresa `$k$` elige un plan de producción `$\mathbf{y}^k \in Y_k \subset \mathbb{R}^L$`, donde los componentes positivos representan productos netos y los negativos representan insumos. El conjunto `$Y_k$` suele satisfacer:

1. **Posibilidad de inacción `$(\mathbf{0} \in Y_k)$`:** La empresa puede cerrar y no producir ni consumir insumos.
2. **Cerradura y convexidad de `$Y_k$`:** Si dos planes tecnológicos son factibles, su combinación lineal convexa también es factible (rendimientos no crecientes a escala o curvas de transformación cóncavas vistas desde el origen).

> **Advertencia metodológica:** Si el conjunto de producción `$Y_k$` no es convexo (por ejemplo, cuando hay rendimientos crecientes a escala o grandes costos fijos), los precios competitivos pueden no sostener un equilibrio general, abriendo paso al monopolio natural.

## Ejemplo numérico: verificación de convexidad y LNS

Considera las preferencias representadas por `$U(x_1, x_2) = x_1 x_2$`. Tomemos dos cestas indiferentes: `$\mathbf{x} = (4, 1)$` y `$\mathbf{y} = (1, 4)$`, ambas con utilidad `$U = 4$`. Evaluemos el punto medio con `$t = 0.5$`:

$$
\begin{aligned}
\mathbf{z} &= 0.5(4, 1) + 0.5(1, 4) = (2.5, 2.5) \\
U(\mathbf{z}) &= (2.5)(2.5) = 6.25 > 4
\end{aligned}
$$

Como `$U(\mathbf{z}) > 4$`, el promedio es estrictamente preferido a los extremos, confirmando la convexidad estricta. Además, para cualquier `$(x_1, x_2) \in \mathbb{R}_+^2$` y cualquier `$\epsilon > 0$`, la cesta `$(x_1 + \epsilon/2, x_2 + \epsilon/2)$` tiene distancia menor a `$\epsilon$` y utilidad estrictamente mayor, verificando la no saciabilidad local.

> **Siguiente paso:** En la [Clase 03](/cursos/microeconomia-ii/microeconomia-ii-03-clase-03-diferenciacion-umg-rms-tts-tmt "Recorderis: Clase 03: Diferenciación Conceptual I (Umg, RMS, TTS y TMT)") dedicaremos una sesión completa a diferenciar cuatro conceptos que causan la mayoría de los errores en los parciales: `$Umg$`, `$RMS$`, `$TTS$` y `$TMT$`.

## Mini-glosario

**Convexidad:** Propiedad de un conjunto según la cual el segmento que une dos puntos cualesquiera del conjunto permanece íntegramente dentro de él.

**Utilidad:** Función numérica continua que asigna un valor mayor a las cestas estrictamente preferidas sin medir intensidad psicológica cardinal.

**Equilibrio:** Asignación y vector de precios donde las elecciones racionales de consumo y producción son factibles y compatibles.

## Referencias

Mas-Colell, A., Whinston, M. D. y Green, J. R. (1995). *Microeconomic Theory*. Oxford University Press.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
