---
title: "Clase 11: Preferencias Reveladas, Dotaciones y Oferta de Trabajo"
course: "microeconomia-i"
order: 11
classType: "clase"
description: "Axiomas WARP y SARP de preferencias reveladas, índices de precios y cantidades de Laspeyres y Paasche, dotaciones iniciales y oferta de trabajo."
math: true
unit: "Unidad 2: Teoría del Consumidor"
conceptos: ["Preferencias reveladas", "WARP y SARP", "Índices Laspeyres y Paasche", "Oferta de trabajo"]
bibliography: "../../referencias.bib"
bloom: "entender, aplicar, analizar"
prerequisites: "microeconomia-i-clase-10"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 10](/cursos/microeconomia-i/microeconomia-i-clase-10) descompusimos las variaciones de demanda conociendo las preferencias. ¿Podemos contrastar la racionalidad de un consumidor observando únicamente sus precios y compras, sin conocer su función de utilidad?

La teoría de las **Preferencias Reveladas** responde afirmativamente, fundamenta los **números índice** de inflación y bienestar, y se combina con las **dotaciones iniciales** para modelar la oferta laboral (Varian, 2014; Mas-Colell et al., 1995).

## Definición de Variables y Supuestos

- $p^t = (p_1^t, p_2^t)$ y $x^t = (x_1^t, x_2^t)$: vectores de precios y cantidades elegidas en el periodo $t$.
- $x^0 R^D x^1$: $x^0$ se **revela directamente preferida** a $x^1$ ($p^0 \cdot x^0 \ge p^0 \cdot x^1$ y $x^0 \ne x^1$).
- $\omega = (\omega_1, \omega_2)$: **dotación inicial** física antes del intercambio.
- $\bar{R}, R, L = \bar{R} - R$: dotación total de tiempo, horas de ocio y horas trabajadas al salario $w$.

## Desarrollo Analítico y Ejemplos Resueltos

### Paso 1: Axiomas WARP y SARP

- **WARP (Axioma Débil):** Si $x^0$ era preferida a $x^1$ ($p^0 \cdot x^0 \ge p^0 \cdot x^1$, $x^0 \ne x^1$), entonces $x^1$ no puede revelarse directamente preferida a $x^0$: necesariamente $p^1 \cdot x^1 < p^1 \cdot x^0$.
- **SARP (Axioma Fuerte):** Extiende WARP a cadenas indirectas ($x^0 R^D x^1 R^D \dots R^D x^k$). Por el Teorema de Afriat, los datos son racionalizables por una utilidad bien comportada si y solo si cumplen SARP.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/preferencia-revelada-warp-light.svg" alt="Dos rectas presupuestarias cruzadas donde A es asequible bajo pB y B es asequible bajo pA, violando el Axioma Débil WARP." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/preferencia-revelada-warp-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: violación gráfica de WARP al cruzarse las rectas presupuestarias entre cestas elegidas.</figcaption>
</figure>

#### Ejemplo resuelto 1: Prueba algebraica de WARP

En el periodo $0$, $p^0 = (2, 1)$ y el consumidor elige $x^0 = (3, 4)$ (gasto $10$). En el periodo $1$, $p^1 = (1, 2)$ y elige $x^1 = (4, 2)$ (gasto $8$).
1. Costo de $x^1$ a precios $p^0$: $2(4) + 1(2) = 10 \le 10$ ($x^0 R^D x^1$).
2. Costo de $x^0$ a precios $p^1$: $1(3) + 2(4) = 11 > 8$.
3. Como $x^0$ era inasequible en $1$, no hay contradicción: los datos **satisfacen WARP**.

### Paso 2: Números Índice de Laspeyres y Paasche

| Índice | Fórmula | Criterio de bienestar |
| :--- | :--- | :--- |
| **Cantidades de Laspeyres ($L_Q$)** | $\frac{p^0 \cdot x^1}{p^0 \cdot x^0}$ | Si $L_Q < 1 \implies x^0 \succ x^1$ (empeoró) |
| **Cantidades de Paasche ($P_Q$)** | $\frac{p^1 \cdot x^1}{p^1 \cdot x^0}$ | Si $P_Q > 1 \implies x^1 \succ x^0$ (mejoró) |
| **Precios de Laspeyres ($L_P$)** | $\frac{p^1 \cdot x^0}{p^0 \cdot x^0}$ | Sobrecompensa al ajustar pensiones |

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/indices-laspeyres-paasche-light.svg" alt="Evaluación de bienestar entre x0 y xt usando el costo de x0 a precios pt para mostrar que LQ > 1 implica mejora de bienestar." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/indices-laspeyres-paasche-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: evaluación de cambios de bienestar mediante índices de cantidades y rectas presupuestarias.</figcaption>
</figure>

> **Intuición económica:** Indexar salarios o pensiones usando el IPC de Laspeyres ($L_P$) sobrecompensa al hogar porque le permite comprar su cesta antigua completa y además sustituir hacia los bienes que se abarataron relativamente.

### Paso 3: Dotaciones Iniciales y Oferta de Trabajo

Con dotación $\omega = (\omega_1, \omega_2)$, el ingreso depende de los precios: $p_1 x_1 + p_2 x_2 = p_1 \omega_1 + p_2 \omega_2$. La **demanda neta** es $x_1 - \omega_1$. Al variar $p_1$, la recta pivota sobre $\omega$ y la **Ecuación de Slutsky con dotaciones** añade el efecto riqueza de la dotación (Varian, 2014):

$$
\frac{\partial x_1^*}{\partial p_1} = \frac{\partial x_1^h}{\partial p_1} + (\omega_1 - x_1^*)\frac{\partial x_1^*}{\partial W} \tag{MIC1-11.1}
$$

En la **oferta de trabajo**, el agente vende ocio ($L = \bar{R} - R > 0$) sujeto a $pC + wR = w\bar{R} + M_0$. Si $w$ sube, el efecto sustitución encarece el ocio (sube $L$), pero el efecto riqueza como vendedor neto de ocio lo incentiva a disfrutar más ocio (baja $L$); cuando este último domina a salarios altos, la oferta laboral se **dobla hacia atrás**.

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-i/dotaciones-y-oferta-trabajo-light.svg" alt="Panel doble: rotación de la restricción sobre la dotación ω a la izquierda y curva de oferta de trabajo doblada hacia atrás a la derecha." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-i/dotaciones-y-oferta-trabajo-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: restricción presupuestaria con dotación inicial (izquierda) y oferta de trabajo doblada hacia atrás (derecha).</figcaption>
</figure>

#### Ejemplo resuelto 2: Demanda neta ante cambio de precio

Un agricultor tiene dotación $\omega = (10, 2)$ de maíz y tela, con $U(x_1, x_2) = x_1^{0.5} x_2^{0.5}$. Si $p_1 = 2, p_2 = 1$, su riqueza es $W = 2(10) + 1(2) = 22$, por lo que consume $x_1^* = \frac{0.5(22)}{2} = 5.5 < 10$ (vendedor neto de $4.5$ unidades de maíz) y $x_2^* = 11$ (comprador neto de $9$ unidades de tela).

> **Intuición económica:** Para un vendedor neto de vivienda o trabajo, una subida en el precio del bien que vende eleva su riqueza real y mejora su bienestar, a diferencia de un comprador neto.

> **Error común:** Evaluar el bienestar tras un alza salarial únicamente por si aumentan las horas trabajadas. Si un trabajador trabaja menos horas cuando sube su salario, no está peor: está usando parte de su mayor riqueza real para comprar más ocio.

> **Advertencia metodológica:** En el análisis con dotaciones, distingue siempre entre **demanda bruta** ($x_1^*$) y **demanda neta** ($x_1^* - \omega_1$); esta última es la que entra en el equilibrio de mercado.

## Mini-glosario

- **Preferencia revelada:** Criterio empírico donde una cesta elegida frente a otra asequible demuestra ser preferida.
- **Consistencia:** Cumplimiento de WARP y SARP que garantiza que las elecciones observadas provienen de un agente racional.
- **Dotación inicial:** Cesta física de bienes o tiempo poseída antes de intercambiar en el mercado.
- **Utilidad:** Ordenamiento de bienestar que puede inferirse parcialmente mediante índices de Laspeyres y Paasche sin observar $U$ directamente.

> **Siguiente paso:** En la [Clase 12: Elección Intertemporal y Medidas de Bienestar](/cursos/microeconomia-i/microeconomia-i-clase-12) aplicamos el modelo de dotaciones al tiempo y comparamos $EC$, $VC$ y $VE$.
