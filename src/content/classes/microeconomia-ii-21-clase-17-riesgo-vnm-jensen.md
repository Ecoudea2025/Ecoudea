---
title: "Clase 17: Loterías, Utilidad Esperada VNM y Jensen"
course: "microeconomia-ii"
order: 21
classType: "clase"
description: "Loterías monetarias, Paradoja de San Petersburgo, axiomas de Von Neumann-Morgenstern y demostración de la Desigualdad de Jensen."
math: true
interactive: true
unit: "Unidad 5: Elección bajo Riesgo"
bloom: [entender, aplicar, analizar]
conceptos: ["Utilidad esperada", "Desigualdad de Jensen", "Aversión al riesgo"]
---

## Loterías monetarias y la Paradoja de San Petersburgo

> **Conexión previa:** Hasta la Unidad 4 los consumidores conocían con certeza las cestas que recibían. En esta Unidad 5 levantamos el supuesto de certidumbre: ahora las elecciones producen resultados aleatorios en distintos estados de la naturaleza.

Formalizamos una situación riesgosa mediante una **lotería monetaria** `$f = (W_1, W_2, \dots, W_S; p_1, p_2, \dots, p_S)$`, donde `$W_s$` es la riqueza obtenida en el estado `$s$` y `$p_s \ge 0$` es su probabilidad de ocurrencia con `$\sum_{s=1}^S p_s = 1$`. El **valor esperado** de la lotería es:

$$
\begin{aligned}
E[W] = \sum_{s=1}^S p_s W_s
\end{aligned}
$$

¿Basta el valor esperado para ordenar loterías? En 1713, Nicolás Bernoulli planteó la **Paradoja de San Petersburgo**: se lanza una moneda justa hasta que salga cara en el lanzamiento `$k$`, pagando `$\$2^k$`. El valor esperado del juego es infinito:

$$
\begin{aligned}
E[W] = \sum_{k=1}^\infty \left(\frac{1}{2}\right)^k 2^k = \sum_{k=1}^\infty 1 = \infty
\end{aligned}
$$

Sin embargo, casi nadie estaría dispuesto a pagar siquiera `$\$20$` por jugar esta lotería. Daniel Bernoulli resolvió la paradoja proponiendo que los individuos no maximizan dinero esperado, sino **utilidad esperada**, con una función cóncava `$(U(W) = \ln W)$` que refleja **utilidad marginal decreciente de la riqueza**: cada peso adicional aporta menos felicidad cuando ya se es rico que cuando se es pobre.

## Teoría de la Utilidad Esperada de Von Neumann-Morgenstern (VNM)

En 1944, Von Neumann y Morgenstern demostraron que si las preferencias sobre loterías cumplen completitud, transitividad y dos axiomas clave adicionales —**continuidad** e **independencia**—, entonces existe una función de utilidad elemental `$U(W)$` (única salvo transformaciones afines positivas `$a + b U(W)$` con `$b > 0$`, respectivamente) tal que una lotería `$f$` es preferida a `$g$` si y solo si:

$$
\begin{aligned}
E[U(f)] = \sum_{s=1}^S p_s U(W_s) > \sum_{s=1}^S q_s U(W_s) = E[U(g)]
\end{aligned}
$$

1. **Axioma de continuidad:** Ningún premio ni pérdida es infinitamente bueno o malo como para impedir construir una lotería equivalente entre extremos.
2. **Axioma de independencia:** Si `$f \succsim g$`, entonces al mezclar ambas loterías con una tercera lotería `$h$` bajo idéntica probabilidad `$\alpha \in (0, 1)$`, el orden no se invierte: `$\alpha f + (1-\alpha)h \succsim \alpha g + (1-\alpha)h$`. Esto hace que la utilidad esperada sea **lineal en las probabilidades**.

> **Advertencia metodológica:** A diferencia de la utilidad ordinal de la Unidad 1 (invariante ante cualquier transformación creciente), la función `$U(W)$` de VNM es **cardinal hasta transformaciones lineales positivas**: no puedes elevar `$U(W)$` al cuadrado ni tomar su logaritmo sin cambiar la actitud frente al riesgo del individuo.

## Desigualdad de Jensen y aversión al riesgo

Decimos que un individuo es **averso al riesgo** si prefiere recibir con certeza el valor esperado `$E[W]$` de cualquier lotería justa en lugar de correr el riesgo de la lotería misma: `$U(E[W]) > E[U(W)]$`. Por la **Desigualdad de Jensen**, esta propiedad equivale geométricamente a que la función `$U(W)$` sea **estrictamente cóncava** `$(U''(W) < 0)$`.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/jensen-equivalente-cierto-light.svg" alt="Desigualdad de Jensen, equivalente cierto y prima de riesgo" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/jensen-equivalente-cierto-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Desigualdad de Jensen, equivalente cierto y prima de riesgo.</figcaption>
</figure>
Para verlo con claridad, considera una lotería con dos resultados `$W_1 = 16$` y `$W_2 = 100$` equiprobables `$(p = 0.5)$` y un agente con `$U(W) = \sqrt{W}$`:

$$
\begin{aligned}
E[W] &= 0.5(16) + 0.5(100) = 58 \\
U(E[W]) &= \sqrt{58} \approx 7.62 \\
E[U(W)] &= 0.5\sqrt{16} + 0.5\sqrt{100} = 0.5(4) + 0.5(10) = 7.00
\end{aligned}
$$

Como `$7.62 > 7.00$`, la cuerda que une `$(16, 4)$` con `$(100, 10)$` queda estrictamente por debajo de la curva cóncava `$\sqrt{W}$`: el agente prefiere `$58$` seguros antes que jugar la lotería.

> **Espacio para gráfica 1:** Modifica `$W_1$`, `$W_2$`, la probabilidad `$p$` y la curvatura `$\gamma_R$` en el laboratorio interactivo para ver cómo cambia la brecha de Jensen y el equivalente cierto.

<eco-lab model="micro2-riesgo-jensen" layout="3"></eco-lab>

## Actitudes frente al riesgo comparadas

| Actitud frente al riesgo | Desigualdad de Jensen | Curvatura de `$U(W)$` | Ejemplo funcional |
| :--- | :--- | :--- | :--- |
| **Averso al riesgo** | `$U(E[W]) > E[U(W)]$` | Estrictamente cóncava `$(U'' < 0)$` | `$U(W) = \sqrt{W}$`, `$\ln W$` |
| **Neutral al riesgo** | `$U(E[W]) = E[U(W)]$` | Lineal `$(U'' = 0)$` | `$U(W) = a + bW$` |
| **Amante al riesgo** | `$U(E[W]) < E[U(W)]$` | Estrictamente convexa `$(U'' > 0)$` | `$U(W) = W^2$` |

> **Siguiente paso:** En la [Clase 18](/cursos/microeconomia-ii/microeconomia-ii-22-clase-18-diferenciacion-aversion-riesgo "Recorderis: Clase 18: Diferenciación Conceptual III (Arrow-Pratt y Prima)") dedicaremos una sesión completa de diferenciación conceptual a las medidas de aversión al riesgo de Arrow-Pratt (como `$\gamma_A$` frente a `$\gamma_R$`, respectivamente), las familias CARA y CRRA, el equivalente cierto y la prima de riesgo.

## Mini-glosario

**Utilidad:** Índice cardinal VNM cuya curvatura determina la actitud del agente frente a la incertidumbre.

**Aversión al riesgo:** Preferencia por recibir el valor esperado con certeza en lugar de enfrentar una lotería riesgosa con la misma media.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Mas-Colell, A., Whinston, M. D. y Green, J. R. (1995). *Microeconomic Theory*. Oxford University Press.
