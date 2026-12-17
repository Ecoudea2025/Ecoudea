---
title: "Clase 06B: Funciones Trigonométricas e Inversas"
course: "matematicas-i"
order: 10
classType: "clase"
description: "Círculo unitario, funciones trigonométricas, amplitud y periodo, identidades fundamentales y funciones trigonométricas inversas."
math: true
unit: "Unidad 3: Desigualdades y Funciones"
conceptos: ["Funciones trigonométricas", "Círculo unitario", "Identidades trigonométricas", "Funciones trigonométricas inversas"]
---

## Motivación y Puente Conceptual

> **Conexión previa:** Tras estudiar el crecimiento y decaimiento monótono con exponenciales y logaritmos en la [Clase 06A](/cursos/matematicas-i/matematicas-i-clase-06a-exponenciales-y-logaritmos), cerramos la **Unidad 3** con las **funciones periódicas** e inversas trigonométricas.

En economía y series de tiempo, las ondas sinusoidales modelan fluctuaciones estacionales (ventas minoristas en diciembre, consumo eléctrico, ciclos agrícolas), mientras que las trigonométricas inversas aparecen de forma natural al calcular integrales de funciones racionales en cursos posteriores.

## Definición de Variables y Supuestos

- $t \in \mathbb{R}$: ángulo medido en **radianes** sobre el círculo unitario $x^2 + y^2 = 1$ ($\pi\text{ rad} = 180^\circ$).
- $A, B, C, D$: parámetros de la onda $y = D + A\sin(Bx + C)$, con amplitud $|A|$, periodo $2\pi/|B|$ y desfase $-C/B$.
- $\arcsin x, \arccos x, \arctan x$: ramas principales de las funciones trigonométricas inversas.

## Desarrollo Analítico y Visual

### Paso 1: Círculo Unitario y las Seis Funciones Trigonométricas

:::definicion Funciones circulares

Para todo número real $t$ que recorre un arco de longitud $t$ sobre el círculo unitario $x^2 + y^2 = 1$ desde $(1, 0)$, el punto terminal tiene coordenadas $P(t) = (\cos t, \sin t)$. A partir de allí se definen:
$$
\tan t = \frac{\sin t}{\cos t}, \quad \cot t = \frac{\cos t}{\sin t}, \quad \sec t = \frac{1}{\cos t}, \quad \csc t = \frac{1}{\sin t} \tag{M1-6B.1}
$$
en todos los puntos donde los denominadores no se anulen.

:::

Al sustituir $x = \cos t$ y $y = \sin t$ en $x^2 + y^2 = 1$ obtenemos la identidad pitagórica fundamental y sus derivadas al dividir por $\cos^2 t$ o usar ángulos dobles:

$$
\sin^2 x + \cos^2 x = 1, \qquad 1 + \tan^2 x = \sec^2 x, \qquad \sin(2x) = 2\sin x \cos x \tag{M1-6B.2}
$$

Además, $\cos(-x) = \cos x$ es una función **par**, mientras que $\sin(-x) = -\sin x$ y $\tan(-x) = -\tan x$ son funciones **impares**.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/trigonometricas-light.svg" alt="Gráficas de sen(x), cos(x) y tan(x) con sus asíntotas verticales en múltiplos impares de π/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/trigonometricas-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: periodicidad de sen(x) y cos(x) (periodo 2π) frente a tan(x) (periodo π y asíntotas en ±π/2).</figcaption>
</figure>

#### Ejemplo resuelto 1: Parámetros de una onda estacional

Considere la serie de ventas estacionales $V(t) = 120 + 30\sin\left(\frac{\pi}{6}t - \frac{\pi}{2}\right)$, donde $t$ se mide en meses. Determine su valor promedio, amplitud y periodo:

1. **Nivel base (desplazamiento vertical):** $D = 120$ unidades mensuales promedio.
2. **Amplitud:** $|A| = 30$ unidades (las ventas oscilan entre $120 - 30 = 90$ y $120 + 30 = 150$).
3. **Periodo:** $T = \dfrac{2\pi}{B} = \dfrac{2\pi}{\pi/6} = 12$ meses (ciclo anual completo).

### Paso 2: Restricción de Dominios y Funciones Trigonométricas Inversas

Como $\sin x, \cos x$ y $\tan x$ son periódicas, fallan la prueba de la recta horizontal en todo $\mathbb{R}$. Para poder invertirlas, restringimos sus dominios a un intervalo donde recorran todo su rango de forma estrictamente monótona:

| Función inversa | Dominio | Rango (valor principal) |
| :--- | :--- | :--- |
| $y = \arcsin x = \sin^{-1} x$ | $[-1, 1]$ | $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$ |
| $y = \arccos x = \cos^{-1} x$ | $[-1, 1]$ | $[0, \pi]$ |
| $y = \arctan x = \tan^{-1} x$ | $(-\infty, \infty)$ | $\left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$ |

> **Error común:** Confundir $\sin^{-1} x$ con el recíproco $\frac{1}{\sin x}$. El superíndice $-1$ en $\sin^{-1} x$ denota **función inversa** ($\arcsin x$), mientras que el recíproco multiplicativo de $\sin x$ se escribe $(\sin x)^{-1} = \csc x$.

<figure class="eco-figure">
  <img src="/assets/figures/matematicas-i/inversas-trig-light.svg" alt="Reflexión de sen(x) sobre y=x para obtener arcsen(x) y gráfica de arctan(x) con asíntotas y = ±π/2." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/matematicas-i/inversas-trig-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: funciones trigonométricas inversas arcsen(x) (izquierda) y arctan(x) con sus asíntotas horizontales (derecha).</figcaption>
</figure>

#### Ejemplo resuelto 2: Evaluación exacta y composición con triángulo rectángulo

1. Calcule $\arcsin\left(-\frac{1}{2}\right)$ y $\arccos\left(-\frac{1}{2}\right)$.
   - Buscamos $\theta \in [-\pi/2, \pi/2]$ tal que $\sin\theta = -1/2$: como es el cuarto cuadrante, $\theta = -\frac{\pi}{6}$.
   - Buscamos $\phi \in [0, \pi]$ tal que $\cos\phi = -1/2$: en el segundo cuadrante, $\phi = \frac{2\pi}{3}$.

2. Simplifique $\cos(\arctan x)$ para todo $x \in \mathbb{R}$.
   - Sea $\theta = \arctan x \in (-\pi/2, \pi/2)$, de modo que $\tan\theta = \frac{x}{1}$ y $\cos\theta > 0$.
   - Construyendo un triángulo rectángulo con cateto opuesto $x$ y cateto adyacente $1$, la hipotenusa vale $\sqrt{1 + x^2}$. Por tanto:
     $$
     \cos(\arctan x) = \frac{1}{\sqrt{1 + x^2}}
     $$

## Mini-glosario

- **Radián:** Unidad de ángulo en la que la medida coincide con la longitud de arco sobre la circunferencia de radio $1$.
- **Amplitud y periodo:** Mitad de la variación pico-a-pico ($|A|$) y longitud mínima de repetición ($2\pi/|B|$) de una onda sinusoidal.
- **Rama principal:** Intervalo restringido donde una función trigonométrica es inyectiva y admite función inversa única.

> **Siguiente paso:** En la [Clase 07A: Límites, Laterales y Formas Indeterminadas](/cursos/matematicas-i/matematicas-i-clase-07a-limites-laterales-y-formas-indeterminadas) iniciamos la **Unidad 4** analizando el comportamiento de todas estas funciones cerca de puntos críticos y huecos.
