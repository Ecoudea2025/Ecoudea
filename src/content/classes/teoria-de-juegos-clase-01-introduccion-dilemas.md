---
title: "Clase 01: Interacción Estratégica, Dilemas Clásicos y el Factor Tiempo"
course: "teoria-de-juegos"
order: 2
classType: "clase"
description: "Introducción intuitiva a los juegos no cooperativos a través del Dilema del Prisionero, la Batalla de los Sexos (simultánea vs. secuencial) y el Juego Simple de Entrada."
math: true
unit: "Unidad 1: Estructura Teórica"
conceptos: ["Dilema del Prisionero", "Batalla de los Sexos", "Juego de entrada", "Interdependencia estratégica"]
---

## ¿Qué Hace que un Problema sea un "Juego"?

En el lenguaje cotidiano, la palabra *juego* evoca entretenimiento. En economía, un **juego no cooperativo** está lejos de ser un pasatiempo: describe cualquier proceso de **interacción estratégica** entre individuos racionales (personas, firmas, gobiernos o sindicatos) sujeto a **reglas específicas** y a la **información disponible**, donde cada desenlace posible tiene asociado un **pago** para cada participante.

Para diagnosticar cualquier situación estratégica antes de escribir una sola ecuación, siempre nos haremos cinco preguntas fundamentales:

1. **¿Quiénes deciden?** El conjunto de jugadores `$N$`.
2. **¿Cuándo deciden?** De forma **simultánea** (sin observar lo que hace el otro) o **secuencial** (observando movimientos previos).
3. **¿Qué pueden hacer?** Las acciones disponibles en cada momento.
4. **¿Qué saben al decidir?** Si la información es **perfecta**, **imperfecta** o **incompleta**.
5. **¿Qué obtienen al final?** Los pagos o utilidades que reflejan cómo evalúan cada resultado.

---

## Caso 1: El Dilema del Prisionero (Cuando la Racionalidad Individual Choca con el Bienestar Colectivo)

Imagina que dos individuos son detenidos y aislados en celdas independientes, sin posibilidad de comunicarse ni de firmar acuerdos vinculantes. La fiscalía les plantea por separado la posibilidad de **delatar `$(D)$`** o **no delatar `$(N)$`** al compañero:

* Si ambos delatan `$((D, D))$`, cada uno recibe `10` años de cárcel.
* Si solo uno delata y el otro guarda silencio, quien delata queda libre (`0` años) y el otro recibe `12` años de condena.
* Si ninguno colabora con la fiscalía `$((N, N))$`, ambos reciben una condena mínima de `1` año por cargos menores.

Si identificamos los pagos como el negativo de los años de cárcel (a mayor número, mejor resultado), la matriz de pagos queda así:

| Jugador 1 \ Jugador 2 | Delatar `$(D)$` | No delatar `$(N)$` |
| :--- | :--- | :--- |
| **Delatar `$(D)$`** | `$-10, -10$` | `$0, -12$` |
| **No delatar `$(N)$`** | `$-12, 0$` | `$-1, -1$` |

Ponte en los zapatos del Jugador 1:
* *Si crees que el Jugador 2 va a delatar `$(D)$`:* prefieres delatar `$(-10 > -12)$`.
* *Si crees que el Jugador 2 va a callar `$(N)$`:* también prefieres delatar `$(0 > -1)$`.

> **Intuición estratégica:** Sin importar lo que haga el otro, **delatar siempre paga estrictamente más**. Como el juego es simétrico, ambos jugadores razonan igual y terminan en `$(D, D)$` con pagos `$(-10, -10)$`, aunque ambos estarían muchísimo mejor en `$(N, N)$` con `$(-1, -1)$`. La racionalidad individual no garantiza eficiencia colectiva (Pareto).

---

## Caso 2: La Batalla de los Sexos (Coordinación y el Poder del Tiempo)

No todos los conflictos son de pura oposición como el Dilema del Prisionero. Consideremos a una pareja —**Ella (Jugador 1)** y **Él (Jugador 2)**— que acuerda salir juntos un día determinado, pero no tiene teléfono para comunicarse y debe decidir **simultáneamente** a dónde ir: al **Estadio a ver fútbol `$(F)$`** o al **Centro Comercial de compras `$(C)$`**.

Sus preferencias combinan un conflicto de gustos con un fuerte deseo de estar juntos:
* Ambos prefieren estar juntos en cualquier lugar que separados (`$(3,2)$` o `$(2,3)$` frente a `$(1,1)$` o `$(0,0)$`).
* Pero **Ella** prefiere ir al fútbol `$(3 > 2)$`, mientras que **Él** prefiere ir de compras `$(3 > 2)$`.

| Ella (1) \ Él (2) | Fútbol `$(F)$` | Compras `$(C)$` |
| :--- | :--- | :--- |
| **Fútbol `$(F)$`** | `$3, 2$` | `$1, 1$` |
| **Compras `$(C)$`** | `$0, 0$` | `$2, 3$` |

En la versión simultánea hay **dos equilibrios estables posibles**: `$(F, F)$` y `$(C, C)$`. Si ambos esperan encontrarse en el estadio, ninguno quiere desviarse solo; si ambos esperan verse en el centro comercial, tampoco. La teoría estática por sí sola no puede predecir cuál de los dos ocurrirá.

### ¿Qué pasa si alteramos la estructura temporal? (Versión Secuencial)

Supongamos ahora que, el día del encuentro, Él sí tiene el teléfono encendido y disponible para recibir un mensaje. Inicialmente Él intentó "forzar" el acuerdo de ir de compras. Ella, molesta, toma un taxi hasta el estadio y le envía un mensaje definitivo: *"Aquí estoy en el estadio, venga; ya no tengo tiempo de ir hasta el centro comercial"*.

Tomando como un hecho consumado que Ella ya está en el estadio `$(F)$`, ¿qué es lo único racional que Él puede hacer? Ir al estadio y encontrarse con ella `$(2 > 1)$`, logrando el resultado `$(F, F)$` con pagos `$(3, 2)$`.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/batalla-sexos-secuencial-light.svg" alt="Árbol de decisión secuencial de la Batalla de los Sexos donde Ella elige primero Fútbol o Compras y Él responde después, destacando la senda de equilibrio (F, F) con pagos (3, 2)." class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/batalla-sexos-secuencial-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: al mover primero y comprometerse de forma observable, Ella elimina el equilibrio (C, C) y fuerza la coordinación en (F, F).</figcaption>
</figure>

> **Lección clave:** Los pagos no cambiaron ni un milímetro respecto a la tabla original. Lo único que cambió fue la **estructura temporal del juego** (de simultáneo a secuencial). En Teoría de Juegos, **quién mueve primero y qué logra observar el segundo** altera radicalmente el resultado.

---

## Caso 3: El Juego Simple de Entrada (Amenazas y Anticipación)

Llevemos esta lógica secuencial a la organización industrial. Considera dos empresas, la **Firma 1** (entrante potencial) y la **Firma 2** (monopolista establecido):

1. Primero, la **Firma 1** decide si **Entra `$(E)$`** al mercado o **No entra `$(N)$`**.
2. Solo si la Firma 1 entra, la **Firma 2** observa la entrada y decide si **Pelea `$(P)$`** mediante una guerra de precios predatoria o **Concede `$(C)$`** compartiendo el mercado.

Los beneficios del monopolio son `2` millones de dólares:
* Si la Firma 1 **No entra `$(N)$`**, gana `0` y la Firma 2 conserva todo el monopolio (`2` millones): pago `$(0, 2)$`.
* Si la Firma 1 **Entra `$(E)$`** y la Firma 2 **Concede `$(C)$`**, se reparten el mercado equitativamente: pago `$(1, 1)$`.
* Si la Firma 1 **Entra `$(E)$`** y la Firma 2 **Pelea `$(P)$`**, ambas incurren en pérdidas de `1` millón: pago `$(-1, -1)$`.

Anticipando el futuro: si la Firma 1 entra, la Firma 2 estará frente a una disyuntiva real entre ganar `1` (concediendo) o perder `-1` (peleando). Aunque la Firma 2 grite antes del juego *"si entras, te destruyo con una guerra de precios"*, cuando la entrada ya ocurrió esa amenaza **no es creíble**: a la Firma 2 le conviene conceder `$(1 > -1)$`. Sabiendo eso desde el inicio, la Firma 1 entra y el desenlace razonable es `$(E, C)$`.

---

## Síntesis: Tres Ideas que Guían Todo el Curso

| Juego | Estructura Temporal | Dilema Central | Enseñanza para el Economista |
| :--- | :--- | :--- | :--- |
| **Dilema del Prisionero** | Simultáneo | Conflicto entre incentivo individual y óptimo social | La racionalidad individual puede atrapar a los agentes en equilibrios ineficientes. |
| **Batalla de los Sexos** | Simultáneo vs. Secuencial | Múltiples equilibrios vs. ventaja del primer jugador | Cambiar el orden de movimientos rompe empates estratégicos. |
| **Juego de Entrada** | Secuencial | Credibilidad de las amenazas futuras | No basta analizar pagos aislados; hay que anticipar qué será óptimo *después* de cada acción. |

En la siguiente clase traduciremos estos árboles intuitivos a la **notación formal de la Forma Extensiva** basada en teoría de grafos, descifrando paso a paso cada símbolo `$(K, Z, R, P, H_i)$`.
