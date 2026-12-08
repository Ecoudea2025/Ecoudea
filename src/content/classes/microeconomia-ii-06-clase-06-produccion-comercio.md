---
title: "Clase 06: Equilibrio General con Producción y Comercio"
course: "microeconomia-ii"
order: 6
classType: "clase"
description: "Deducción paso a paso de la FPP cóncava, condición RMS = Px/Py = TMT, equilibrio en autarquía y ganancias del comercio internacional."
math: true
interactive: true
unit: "Unidad 1: Equilibrio General"
bloom: [entender, aplicar, analizar]
conceptos: ["Frontera de posibilidades de producción", "Autarquía", "Apertura comercial"]
---

## Planteamiento del modelo con producción y rendimientos decrecientes

> **Conexión previa:** En la [Clase 05](/cursos/microeconomia-ii/microeconomia-ii-05-clase-05-walras-existencia-bienestar "Recorderis: Clase 05: Equilibrio Walrasiano, Ley de Walras y Teoremas") resolvimos el equilibrio de intercambio puro donde las cantidades totales `$\bar{X}$` y `$\bar{Y}$` eran fijas. Ahora la sociedad decide cuánto producir de cada bien asignando un factor escaso, el trabajo `$\bar{L}$`, entre dos sectores productivos.

Consideremos una economía con un consumidor representativo cuyas preferencias son Cobb-Douglas: `$U(X, Y) = X^\alpha Y^{1-\alpha}$` con `$\alpha \in (0, 1)$`. La dotación total de trabajo es `$\bar{L} = 100$` horas, de modo que la restricción de recursos es `$L_x + L_y = 100$`. Las tecnologías de producción presentan rendimientos marginales decrecientes:

$$
\begin{aligned}
X = \frac{1}{2}\sqrt{L_x}, \qquad Y = \sqrt{L_y}
\end{aligned}
$$

Para obtener la ecuación explícita de la **Frontera de Posibilidades de Producción (FPP)**, despejamos el trabajo requerido en cada sector y lo sustituimos en la restricción total de trabajo:

$$
\begin{aligned}
\sqrt{L_x} = 2X &\implies L_x = 4X^2 \\
\sqrt{L_y} = Y &\implies L_y = Y^2 \\
4X^2 + Y^2 &= 100
\end{aligned}
$$

Esta ecuación corresponde al primer cuadrante de una elipse: si todo el trabajo se destina a `$Y$`, la producción máxima es `$Y_{\max} = \sqrt{100} = 10$` (con `$X = 0$`, respectivamente); si todo se destina a `$X$`, el máximo es `$X_{\max} = \sqrt{25} = 5$` (con `$Y = 0$`, respectivamente). Como los exponentes de `$L_x$` y `$L_y$` son menores que 1, trasladar trabajo hacia `$X$` vuelve cada vez más escaso el factor en `$Y$`, generando una **FPP estrictamente cóncava** hacia el origen.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/fpp-tmt-autarquia-light.svg" alt="FPP cóncava, TMT y tangencia en equilibrio autárquico" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/fpp-tmt-autarquia-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: FPP cóncava, TMT y tangencia en equilibrio autárquico.</figcaption>
</figure>
## Deducción de la `$TMT$` y condición de eficiencia global

Para calcular la pendiente de la FPP, derivamos implícitamente `$4X^2 + Y^2 = 100$` respecto a `$X$`:

$$
\begin{aligned}
8X + 2Y \frac{dY}{dX} &= 0 \\
TMT_{x,y} = -\frac{dY}{dX} &= \frac{4X}{Y} = \frac{4X}{\sqrt{100 - 4X^2}}
\end{aligned}
$$

Observa que a medida que aumenta `$X$`, el numerador `$4X$` sube y el denominador `$Y$` baja, confirmando que el costo de oportunidad `$TMT_{x,y}$` es estrictamente creciente. En una economía descentralizada competitiva, el consumidor iguala `$RMS_{x,y} = P_x / P_y$` y las empresas maximizadoras de beneficio igualan el precio relativo al cociente de costos marginales `$P_x / P_y = CMg_x / CMg_y = TMT_{x,y}$`. Por lo tanto, el equilibrio general con producción exige la triple igualdad:

$$
\begin{aligned}
RMS_{x,y} = \frac{P_x}{P_y} = TMT_{x,y}
\end{aligned}
$$

> **Intuición económica:** Esta triple igualdad garantiza tres eficiencias simultáneas: los consumidores valoran ambos bienes en la misma proporción `$(RMS)$`, las empresas producen al menor costo sobre la FPP, y la composición de la producción coincide con los gustos de los consumidores `$(RMS = TMT)$`.

## Cálculo paso a paso del equilibrio en autarquía `$(\alpha = 0.5)$`

Tomemos `$\alpha = 0.5$`, por lo que `$U(X, Y) = X^{0.5} Y^{0.5}$` y `$RMS_{x,y} = Y / X$`. Igualamos `$RMS_{x,y} = TMT_{x,y}$`:

$$
\begin{aligned}
\frac{Y}{X} &= \frac{4X}{Y} \implies Y^2 = 4X^2
\end{aligned}
$$

Sustituimos `$Y^2 = 4X^2$` en la ecuación de la FPP `$(4X^2 + Y^2 = 100)$`:

$$
\begin{aligned}
4X^2 + 4X^2 &= 100 \implies 8X^2 = 100 \implies X_A^* = \sqrt{12.5} \approx 3.54 \\
Y_A^* &= \sqrt{4(12.5)} = \sqrt{50} \approx 7.07
\end{aligned}
$$

Calculamos el precio relativo de autarquía y el bienestar alcanzado en el punto `$E$`:

$$
\begin{aligned}
\left(\frac{P_x}{P_y}\right)_A^* &= \frac{4 X_A^*}{Y_A^*} = \frac{4 \sqrt{12.5}}{\sqrt{50}} = \frac{4 \sqrt{12.5}}{2 \sqrt{12.5}} = 2.00 \\
U_A^* &= (3.5355)^{0.5} (7.0711)^{0.5} = \sqrt{25} = 5.00
\end{aligned}
$$

## Apertura al comercio internacional y ganancias de bienestar

Supongamos ahora que el país se abre al comercio internacional como economía pequeña y enfrenta un precio mundial distinto al de autarquía, por ejemplo `$(P_x / P_y)_M = 3.00 > 2.00$`. Como el bien `$X$` se paga más caro en el mundo que en casa, las empresas expanden la producción de `$X$` hasta igualar `$TMT = 3.00$`:

$$
\begin{aligned}
\frac{4X}{Y} = 3 &\implies Y = \frac{4}{3} X \\
4X^2 + \frac{16}{9} X^2 &= 100 \implies \frac{52}{9} X^2 = 100 \\
X_{P}' &= \sqrt{\frac{900}{52}} \approx 4.16, \qquad Y_{P}' = \frac{4}{3}(4.16) \approx 5.55
\end{aligned}
$$

A los precios mundiales, el ingreso nacional medido en unidades de `$Y$` `$(P_y = 1, P_x = 3)$` es `$M = 3(4.16) + 5.55 \approx 18.03$`. El consumidor optimiza su presupuesto gastando la mitad en cada bien `$(\alpha = 0.5)$`:

$$
\begin{aligned}
X_C'' &= \frac{0.5(18.03)}{3} \approx 3.00, \qquad Y_C'' = 0.5(18.03) \approx 9.01 \\
U_M^* &= \sqrt{3.00 \times 9.01} \approx 5.20 > 5.00 = U_A^*
\end{aligned}
$$

El país produce en `$E' = (4.16, 5.55)$`, exporta `$4.16 - 3.00 = 1.16$` unidades de `$X$` e importa `$9.01 - 5.55 = 3.46$` unidades de `$Y$`, alcanzando una curva de indiferencia estrictamente superior a la de autarquía.

> **Espacio para gráfica 1:** Modifica el tamaño de la economía `$\bar{L}$`, la preferencia `$\alpha$` y el precio internacional `$P_x / P_y$` en el laboratorio interactivo para observar el desplazamiento entre autarquía `$E$`, producción `$E'$` y consumo `$E''$`.

<eco-lab model="micro2-fpp-comercio" layout="3"></eco-lab>

> **Error común:** Pensar que las ganancias del comercio exigen que el precio internacional de `$X$` sea mayor que el de autarquía. Si `$(P_x / P_y)_M = 1.50 < 2.00$`, el país simplemente invierte su patrón: produce más `$Y$`, exporta `$Y$`, importa `$X$` y también logra un bienestar mayor que en autarquía. Solo cuando el precio mundial coincide exactamente con el precio de autarquía `$(2.00)$` no hay ganancias ni comercio.

> **Siguiente paso:** En la [Clase 07](/cursos/microeconomia-ii/microeconomia-ii-07-clase-07-simulador-robinson-viernes "Recorderis: Clase 07: Simulador Robinson y Viernes (FPP y Especialización)") pasaremos de la FPP cóncava a las FPP lineales con ventaja comparativa de Robinson y Viernes mediante nuestro simulador web interactivo que reemplaza la hoja de Excel del curso.

## Mini-glosario

**Equilibrio:** Situación en la que producción y consumo son compatibles con los precios vigentes, ya sea en economía cerrada o abierta.

**Utilidad:** Nivel de bienestar que aumenta estrictamente al abrirse al comercio siempre que el precio relativo mundial difiera del autárquico.

## Referencias

Nicholson, W. y Snyder, C. (2015). *Teoría microeconómica: Principios básicos y ampliaciones*. Cengage Learning.

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual*. Antoni Bosch.
