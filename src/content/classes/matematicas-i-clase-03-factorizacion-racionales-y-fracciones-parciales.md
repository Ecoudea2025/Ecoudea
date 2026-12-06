---
title: "Clase 03: Factorización, Racionales y Fracciones Parciales"
course: "matematicas-i"
order: 3
classType: "clase"
description: "Factorización, expresiones racionales, racionalización, división sintética, sistemas lineales y fracciones parciales."
math: true
unit: "Unidad 2: Álgebra Real y Geometría Analítica"
conceptos: ["Factorización", "División sintética", "Fracciones parciales"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 02](/cursos/matematicas-i/matematicas-i-clase-02-numeros-reales-exponentes-y-polinomios) dominamos la expansión polinomial. Ahora recorremos el camino inverso —la **factorización**— junto con el manejo de expresiones racionales, sistemas de ecuaciones de equilibrio y descomposición en fracciones parciales, cubriendo los subtemas `2.5` a `2.11` del programa oficial (Grajales et al., 2015).

Estas técnicas son el motor algebraico del cálculo: factorizar y racionalizar levantan indeterminaciones `$0/0$` en límites, la división sintética localiza raíces de funciones de oferta/demanda de grado superior, y las fracciones parciales preparan el terreno para la integración en Matemáticas II.

## Definición de Variables y Supuestos

- `$p(x), q(x)$`: polinomios con `$q(x) \ne 0$` en el cociente racional `$p(x)/q(x)$`.
- `$x - c$`: factor lineal asociado a una raíz real `$c$` donde `$p(c) = 0$`.
- `$q_d(p), q_s(p)$`: cantidades demandada y ofrecida en sistemas lineales de equilibrio.
- `$A, B, C \in \mathbb{R}$`: coeficientes indeterminados en la descomposición en fracciones parciales.

## Desarrollo Analítico y Visual

Presentamos los métodos sistemáticos de factorización, simplificación racional, división sintética, resolución de sistemas lineales y fracciones parciales.

### Paso 1: Factorización y Teoremas del Residuo y del Factor

Factorizar consiste en expresar un polinomio como producto de factores irreducibles en `$\mathbb{R}$`: factor común, agrupación, diferencia de cuadrados, suma/diferencia de cubos y trinomios `$x^2 + bx + c$` y `$ax^2 + bx + c$`.

Para grados `$n \ge 3$`, la **división sintética** entre `$(x - c)$` entrega simultáneamente el cociente y el residuo `$R = p(c)$` (**Teorema del Residuo**). Por el **Teorema del Factor**, `$(x - c)$` es factor de `$p(x)$` si y solo si `$p(c) = 0$`.

> **Common misconception:** Cancelar sumandos en una fracción racional, como escribir `$\frac{x^2 + 3}{x} = x + 3$`. Solo pueden cancelarse **factores multiplicativos comunes** al numerador y al denominador completos, nunca términos aislados de una suma.

### Paso 2: Expresiones Racionales y Racionalización

Para sumar, multiplicar o dividir expresiones racionales `$p(x)/q(x)$`, primero se factorizan todos los denominadores, se halla el mínimo común múltiplo y se restringe el dominio excluyendo los ceros del denominador. La **racionalización** elimina radicales multiplicando por el factor conjugado apropiado:

$$
\frac{\sqrt{x + h} - \sqrt{x}}{h} \cdot \frac{\sqrt{x + h} + \sqrt{x}}{\sqrt{x + h} + \sqrt{x}} = \frac{(x + h) - x}{h\left(\sqrt{x + h} + \sqrt{x}\right)} = \frac{1}{\sqrt{x + h} + \sqrt{x}} \tag{M1-3.1}
$$

### Paso 3: Sistemas de Ecuaciones Lineales y Equilibrio Económico

Un sistema `$2 \times 2$` se resuelve por **sustitución**, **igualación** o **reducción (eliminación)**. En microeconomía, el equilibrio parcial de un mercado competitivo se determina igualando demanda y oferta:

$$
q_d = 120 - 3p, \qquad q_s = -20 + 4p \implies 120 - 3p = -20 + 4p \implies p^* = 20,\; q^* = 60 \tag{M1-3.2}
$$

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/oferta-demanda-lineal-light.svg" alt="Rectas de demanda p = 40 - q/3 y oferta p = 5 + q/4 cruzándose en el equilibrio (60, 20)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/oferta-demanda-lineal-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: equilibrio de mercado obtenido al resolver el sistema lineal 2×2.</figcaption>
</figure>

> **Intuición económica:** Si el Estado fija un impuesto por unidad sobre el productor, la curva de oferta se desplaza verticalmente hacia arriba, generando un nuevo punto de corte con menor cantidad de equilibrio y mayor precio al consumidor.

### Paso 4: Descomposición en Fracciones Parciales

Una fracción racional propia `$\frac{p(x)}{q(x)}$` —con `$\text{grado}(p) < \text{grado}(q)$`; si no, se divide primero— se descompone en suma de fracciones simples según los factores de `$q(x)$`:

1. **Factores lineales distintos:** Cada `$(ax + b)$` aporta `$\frac{A}{ax + b}$`.
2. **Factores lineales repetidos:** Cada `$(ax + b)^k$` aporta `$\sum_{j=1}^k \frac{A_j}{(ax + b)^j}$`.
3. **Factores cuadráticos irreducibles:** Cada `$(ax^2 + bx + c)$` aporta `$\frac{Ax + B}{ax^2 + bx + c}$`.

> **Advertencia metodológica:** Nunca apliques fracciones parciales sin verificar antes que el grado del numerador sea estrictamente menor que el del denominador; de lo contrario, falta el polinomio cociente de la división larga.

> **Intuición económica:** En modelos dinámicos de crecimiento y ajuste de precios en tiempo continuo, descomponer cocientes racionales en fracciones parciales permite separar las trayectorias exponenciales de corto y largo plazo.

## Mini-glosario

- **División sintética:** Algoritmo abreviado para dividir un polinomio `$p(x)$` entre un binomio lineal `$(x - c)$`.
- **Teorema del factor:** Establece que `$(x - c)$` divide exactamente a `$p(x)$` si y solo si `$p(c) = 0$`.
- **Racionalización:** Transformación algebraica que elimina radicales del numerador o denominador mediante multiplicación por el conjugado.
- **Fracción racional propia:** Cociente `$p(x)/q(x)$` donde el grado de `$p(x)$` es estrictamente menor que el de `$q(x)$`.

> **What's next:** En la [Clase 04: Plano Cartesiano, Línea Recta y Circunferencia](/cursos/matematicas-i/matematicas-i-clase-04-plano-cartesiano-recta-y-circunferencia) trasladamos las ecuaciones algebraicas al plano geométrico.
