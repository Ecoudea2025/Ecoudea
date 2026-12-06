---
title: "Clase 10: Descomposición de Slutsky y Hicks y Ley de la Demanda"
course: "microeconomia-i"
order: 10
classType: "clase"
description: "Separación del efecto sustitución y efecto ingreso mediante Slutsky y Hicks, bienes normales, inferiores y Giffen, y ecuación de Slutsky."
unit: "Unidad 2: Teoría del Consumidor"
math: true
conceptos: ["Bien normal", "Bien inferior no-Giffen", "Bien Giffen", "Leontief , `$\\min\\{a x_1, b x_2\\}$`", "Sustitutos perfectos , `$a x_1 + b x_2$`"]
interactive: true
---

Cuando baja el precio de un bien `$p_1$`, el consumidor modifica su elección por dos razones simultáneas: primero, el bien 1 se vuelve relativamente más barato frente al bien 2 (cambio en precios relativos); segundo, el mismo ingreso nominal permite alcanzar cestas antes inasequibles (aumento del poder adquisitivo real). La descomposición de Eugen Slutsky y John Hicks separa rigurosamente ambos mecanismos (Slutsky, 1915; Hicks, 1956).

## El método de Slutsky vs. el método de Hicks

Supóngase que inicialmente el consumidor enfrenta precios `$(p_1, p_2)$` e ingreso `$W$`, eligiendo la cesta `$A = (x_1^A, x_2^A)$` con utilidad `$U_0$`. Ahora el precio del bien 1 cae a `$p_1' < p_1$` y la nueva cesta óptima es `$C = (x_1^C, x_2^C)$` con utilidad `$U_1 > U_0$`. El **efecto total** es `$\Delta x_1 = x_1^C - x_1^A$`. Para aislar el **efecto sustitución** , `$ES$`, del **efecto ingreso** , `$EI$`, existen dos construcciones de compensación (Varian, 2014):

1. **Compensación de Slutsky (poder adquisitivo de la cesta inicial):** Se ajusta el ingreso nominal a `$W' = p_1' x_1^A + p_2 x_2^A$` de modo que la recta presupuestaria compensada pivote exactamente sobre la cesta inicial `$A$` con la nueva pendiente `$-p_1'/p_2$`. El ajuste de ingreso es `$\Delta W = W' - W = x_1^A \Delta p_1$`. La cesta elegida sobre esta recta hipotética es `$B_S$`, definiendo `$ES_{S} = x_1^{B_S} - x_1^A$` y `$EI_{S} = x_1^C - x_1^{B_S}$`.
2. **Compensación de Hicks (utilidad constante):** Se ajusta el ingreso a `$\hat{W} = e(p_1', p_2, U_0)$` para que la recta hipotética sea tangente a la curva de indiferencia original `$U_0$`, generando la cesta intermedia `$B_H = x^h(p_1', p_2, U_0)$`. Aquí `$ES_H = x_1^{B_H} - x_1^A$` y `$EI_H = x_1^C - x_1^{B_H}$` (Hicks, 1956).

> **Intuición económica:** Slutsky mantiene constante la capacidad de comprar exactamente los mismos bienes que antes , `$A$`, permitiendo de hecho alcanzar una utilidad ligeramente superior a `$U_0$`; Hicks mantiene constante exactamente el nivel de bienestar `$U_0$`. Por construcción, el método de Slutsky es directamente observable con datos de precios y cantidades sin conocer la función de utilidad.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-12-slutsky-vs-hicks-light.svg" alt="Descomposición comparada de Slutsky y Hicks ante una caída del precio" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-12-slutsky-vs-hicks-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición comparada de Slutsky y Hicks ante una caída del precio.</figcaption>
</figure>

## Bienes normales, inferiores y la paradoja de Giffen

El signo del efecto sustitución es universal: bajo convexidad (o preferencias reveladas), `$ES$` siempre opera en sentido contrario al cambio del precio , `$\Delta x_1^{s} / \Delta p_1 \le 0$`. Es el signo y el tamaño del efecto ingreso lo que determina la clasificación del bien (Varian, 2014):

- **Bien normal:** Ante una caída de `$p_1$`, el poder adquisitivo real sube y el consumidor demanda más , `$EI > 0$`. Tanto `$ES > 0$` como `$EI > 0$` refuerzan el aumento de `$x_1$`.
- **Bien inferior no-Giffen:** Al subir el poder adquisitivo real, el efecto ingreso reduce el consumo , `$EI < 0$`, pero su magnitud es menor que el efecto sustitución , `$|EI| < |ES|$`, de modo que el efecto total sigue siendo positivo , `$\Delta x_1 > 0$`, y la demanda tiene pendiente negativa.
- **Bien Giffen:** Es un bien fuertemente inferior en el cual el efecto ingreso negativo domina al efecto sustitución , `$|EI| > |ES|$`, haciendo que al bajar el precio caiga la cantidad demandada , `$\Delta x_1 < 0$`, y la curva de demanda ordinaria tenga pendiente positiva.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/fig-11-slutsky-normal-y-giffen-light.svg" alt="Descomposición de Slutsky para un bien normal frente a un bien Giffen" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/fig-11-slutsky-normal-y-giffen-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: descomposición de Slutsky para un bien normal frente a un bien Giffen.</figcaption>
</figure>

## La Ecuación de Slutsky y casos especiales

En términos diferenciales (versión de Hicks-Slutsky), derivando la identidad de dualidad `$x_1^h(p, U_0) = x_1^*(p, e(p, U_0))$` respecto de `$p_1$` y aplicando el Lema de Shephard `$\partial e / \partial p_1 = x_1^h = x_1^*$`, obtenemos la **Ecuación de Slutsky** (Nicholson y Snyder, 2018):

$$
\begin{align*}
\frac{\partial x_1^*}{\partial p_1} &= \frac{\partial x_1^h}{\partial p_1} - x_1^* \frac{\partial x_1^*}{\partial W}
\end{align*}
$$

El primer término del lado derecho es el efecto sustitución (siempre `$\le 0$` por concavidad de `$e$` en este caso), y el segundo término es el efecto ingreso ponderado por el nivel inicial de consumo `$x_1^*$`. Esta ecuación demuestra formalmente la **Ley de la Demanda**: todo bien normal tiene necesariamente una curva de demanda con pendiente negativa, y la única excepción teórica posible (un bien Giffen) requiere un bien inferior con elevada participación en el gasto.

En casos funcionales especiales, la descomposición adopta formas extremas:
- **Leontief , `$\min\{a x_1, b x_2\}$`:** `$ES = 0$` porque los bienes deben consumirse en proporción fija; todo el ajuste proviene del efecto ingreso.
- **Sustitutos perfectos , `$a x_1 + b x_2$`:** Si el cambio de precio cruza el umbral `$p_1/p_2 = a/b$`, todo el salto de una esquina a otra es efecto sustitución puro , `$EI = 0$`.
- **Cuasilineal , `$v(x_1) + x_2$`:** En soluciones interiores `$EI = 0$` sobre el bien 1, por lo que Slutsky y Hicks coinciden con el efecto total , `$\partial x_1^* / \partial p_1 = \partial x_1^h / \partial p_1$`.

Un resultado clásico de política pública derivado de Slutsky es la **devolución de un impuesto a la gasolina**: si el Estado grava la gasolina y devuelve al consumidor exactamente lo recaudado , `$T = t x_1'$`, como transferencia fija, el consumidor sigue empeorando frente a la situación sin impuesto porque el precio relativo sigue distorsionado.

> **Error común:** Creer que todo bien inferior es un bien Giffen. Todo bien Giffen es necesariamente inferior, pero la inmensa mayoría de los bienes inferiores tienen un efecto sustitución mayor que el efecto ingreso y obedecen la Ley de la Demanda.

## Exploración Interactiva en Vivo

Explora en vivo cómo un cambio en $p_1$, $p_2$, el ingreso $I$ o $\alpha$ desplaza el óptimo y separa el efecto sustitución de Slutsky del efecto renta (también disponible en pantalla completa en el [Laboratorio](/laboratorio?model=slutsky-consumidor)):

<eco-lab model="slutsky-consumidor" layout="3"></eco-lab>

## Mini-glosario

- **Efecto sustitución:** Cambio en la cantidad demandada de un bien ante una variación en su precio relativo, manteniendo constante la utilidad (Hicks) o el poder adquisitivo de la cesta inicial (Slutsky).
- **Efecto ingreso:** Cambio en la cantidad demandada provocado exclusivamente por la variación del poder adquisitivo real tras un cambio de precios.
- **Bien Giffen:** Bien fuertemente inferior cuya curva de demanda tiene pendiente positiva porque su efecto ingreso negativo supera en magnitud al efecto sustitución.

> **Siguiente clase:** En la Clase 11 estudiaremos cómo comprobar la racionalidad sin observar la utilidad mediante las Preferencias Reveladas (WARP y SARP) y extenderemos el modelo al caso de dotaciones iniciales y oferta de trabajo.
