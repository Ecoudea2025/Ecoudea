---
title: "Presentación: Teoría de Juegos sin Morir en el Intento"
course: "teoria-de-juegos"
order: 0
classType: "presentacion"
description: "Guía de supervivencia para Teoría de Juegos 1503704: por qué la lógica estratégica manda, cómo traducir la notación y mapa del curso."
math: true
unit: "Presentación del Curso"
bloom: [recordar, entender]
conceptos: ["Forma extensiva", "Equilibrio de Nash", "Subjuegos", "Información incompleta"]
---

## De Qué Trata Esta Materia (Sin Carreta Matemática)

Si abriste las diapositivas oficiales de Teoría de Juegos y sentiste que te estaban hablando en klingon con tanto $\Gamma$, $\widehat{K}$, $\hat{h}$, $\rho_i$ y $G(\Gamma)$, respira profundo: no estás solo. El problema de casi todos los cursos de Teoría de Juegos no es que la materia sea difícil, sino que la disfrazan con una notación de grafo y topología que hace parecer complicado algo que tú ya haces todos los días cuando negocias un precio, cobras un penalti, decides si estudiar o confiar en tu compañero de trabajo en grupo, o juegas póker.

En el fondo, **la Teoría de Juegos es el arte de pensar qué va a hacer el otro sabiendo que el otro está pensando qué vas a hacer tú**. Mientras en Microeconomía I optimizabas solito frente a precios fijos (como si el mundo fuera una piedra inmóvil), aquí tus decisiones chocan con las de otros humanos igual de avispados que tú. Este curso traduce toda la matemática del programa oficial de la Universidad de Antioquia (código `1503704`, profesor Jorge Barrientos Marín) a lógica callejera, intuición económica clara y ejemplos que sí dan ganas de leer. Y cuando aparezca algún jeroglífico griego que toca saber para el parcial, nos burlamos un poquito de lo innecesariamente dramático que suena y te damos un **Traductor de Jeroglíficos** directo al grano.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/panorama-curso-light.svg" alt="Mapa panorámico de las cuatro unidades de Teoría de Juegos" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/panorama-curso-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

## Mapa Completo del Curso y Cómo Aprobarlo

El curso está organizado en cuatro unidades progresivas, catorce clases teóricas con ejercicios resueltos y cuatro prácticas completas que cubren todos los talleres oficiales de la facultad. La idea es que nunca dependas de memorizar fórmulas al vacío, sino de entender qué pregunta estratégica resuelve cada herramienta antes de escribir un solo símbolo.

| Unidad | Pregunta estratégica central | Clases y prácticas |
| :--- | :--- | :--- |
| Unidad 1: Estructura | Cómo dibujar y resumir cualquier conflicto | [Clase 01](/cursos/teoria-de-juegos/teoria-de-juegos-clase-01-introduccion-dilemas "Dilemas reales e introducción"), [Clase 02](/cursos/teoria-de-juegos/teoria-de-juegos-clase-02-forma-extensiva-sin-dolor "Forma extensiva y árboles"), [Clase 03](/cursos/teoria-de-juegos/teoria-de-juegos-clase-03-forma-estrategica-estrategia "Forma estratégica y definición de estrategia") |
| Unidad 2: Simultáneos | Qué pasa cuando todos deciden a ciegas | [Clase 04](/cursos/teoria-de-juegos/teoria-de-juegos-clase-04-dominancia-eieeed-racionalizabilidad "Dominancia, EIEED y racionalizabilidad"), [Clase 05](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas "Equilibrio de Nash en puras y mixtas"), [Clase 06](/cursos/teoria-de-juegos/teoria-de-juegos-clase-06-suma-cero-von-neumann "Juegos de suma cero y Minimax"), [Clase 07](/cursos/teoria-de-juegos/teoria-de-juegos-clase-07-cournot-bertrand-comunes "Cournot, Bertrand y bienes comunes"), [Clase 08](/cursos/teoria-de-juegos/teoria-de-juegos-clase-08-arbitraje-oferta-final-lecturas "Arbitraje de oferta final"), [Taller 1](/cursos/teoria-de-juegos/teoria-de-juegos-practica-01-taller-1 "Práctica 1: Forma extensiva, estratégica y suma cero") y [Taller 2](/cursos/teoria-de-juegos/teoria-de-juegos-practica-02-taller-2 "Práctica 2: Oligopolio, comunes y arbitraje") |
| Unidad 3: Dinámicos | Cómo detectar amenazas vacías y negociar | [Clase 09](/cursos/teoria-de-juegos/teoria-de-juegos-clase-09-amenazas-no-creibles-enps "Amenazas no creíbles y ENPS"), [Clase 10](/cursos/teoria-de-juegos/teoria-de-juegos-clase-10-stackelberg-sindicatos-rubinstein "Stackelberg, sindicatos y Rubinstein"), [Clase 11](/cursos/teoria-de-juegos/teoria-de-juegos-clase-11-juegos-dos-etapas-y-repetidos "Juegos en dos etapas y repetidos") y [Taller 3](/cursos/teoria-de-juegos/teoria-de-juegos-practica-03-taller-3 "Práctica 3: ENPS, Stackelberg y juegos repetidos") |
| Unidad 4: Incertidumbre | Cómo jugar cuando no sabes quién es el rival | [Clase 12](/cursos/teoria-de-juegos/teoria-de-juegos-clase-12-juegos-bayesianos-harsanyi "Juegos bayesianos y Harsanyi"), [Clase 13](/cursos/teoria-de-juegos/teoria-de-juegos-clase-13-equilibrio-bayesiano-perfecto "Equilibrio Bayesiano Perfecto"), [Clase 14](/cursos/teoria-de-juegos/teoria-de-juegos-clase-14-senalizacion-beer-quiche-spence "Señalización: Beer-Quiche y Spence") y [Taller 4](/cursos/teoria-de-juegos/teoria-de-juegos-practica-04-taller-4 "Práctica 4: Bayes-Nash, PBE y señalización") |

En la evaluación oficial del curso (`30%` primer parcial, `35%` segundo parcial y `35%` examen final), la gran mayoría de errores no vienen de no saber derivar, sino de confundir el concepto de **estrategia** (un plan completo para toda contingencia) con una **acción** aislada, o de olvidar verificar si una amenaza en un árbol es realmente creíble. Por eso en cada clase separamos la intuición del formalismo, incluimos laboratorios interactivos donde puedes mover parámetros en vivo, y resolvemos paso a paso los cuatro talleres completos de principio a fin.

## Regla de Oro para Leer Estas Clases

No intentes memorizar las definiciones formales en la primera pasada. Lee primero la historia, entiende por qué un jugador se desviaría o se quedaría quieto, juega con los gráficos y solo al final revisa el cuadro de traducción simbólica. Si entiendes la jugada en español corriente, traducirla a $\Sigma_i$ o $\widehat{\Gamma}$ para el examen te tomará dos minutos.

## Mini-glosario

* **Estrategia:** plan de acción completo que especifica qué hará un jugador en cada situación posible en la que le toque decidir, incluso en ramas a las que espera no llegar.
* **Equilibrio:** perfil de decisiones donde ningún jugador tiene incentivos para cambiar su plan por su cuenta dado lo que hacen los demás.
* **Subjuego:** porción autocontenida de un árbol de decisión que arranca en un nodo conocido sin cortar conjuntos de información.
* **Credibilidad:** propiedad de una promesa o amenaza que al jugador realmente le conviene cumplir si llega el momento de ejecutarla.

## Referencias

* Binmore, K. (2007). *Playing for Real: A Text on Game Theory*. Oxford University Press.
* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Fudenberg, D., y Tirole, J. (1991). *Game Theory*. MIT Press.
