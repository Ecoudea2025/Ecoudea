---
title: "Clase 08A: Funciones de Varias Variables, Curvas de Nivel y Límites"
course: "matematicas-ii"
order: 11
classType: "clase"
description: "Dominios en R², mapas de contorno, curvas de indiferencia e isocuantas, inexistencia de límites por trayectorias y existencia en coordenadas polares."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-07"
math: true
interactive: true
unit: "Unidad 4: Varias Variables"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Cerrada la Unidad 3 con modelos dinámicos de una variable en la [Clase 07](/cursos/matematicas-ii/matematicas-ii-07-clase-07-ecuaciones-diferenciales-y-modelos-exponenciales), abrimos la **Unidad 4: Varias Variables**. En economía, tanto la utilidad del consumidor `$U(x, y)$` como la producción de la firma `$Q(K, L)$` dependen simultáneamente de múltiples insumos (Zill y Wright, Sec. 13.1 y 13.2).

## Definición de Variables y Supuestos

- `$z = f(x, y)$`: campo escalar real definido sobre un dominio `$D \subseteq \mathbb{R}^2$`.
- `$C_k = \{(x, y) \in D : f(x, y) = k\}$`: **curva de nivel** correspondiente a la altura constante `$k$`.
- `$(r, \theta)$`: coordenadas polares con `$x = r\cos\theta$`, `$y = r\sin\theta$` y `$r^2 = x^2 + y^2$`.

## Desarrollo Analítico y Visual

### Paso 1: Dominios en `$\mathbb{R}^2$` y Mapas de Curvas de Nivel

El dominio natural de `$f(x, y)$` es el subconjunto del plano `$xy$` donde todas las operaciones son válidas en los reales (denominadores no nulos, radicandos pares no negativos, argumentos de logaritmos estrictamente positivos). Al proyectar sobre el plano `$xy$` los cortes horizontales `$f(x, y) = k$`, obtenemos el **mapa de curvas de nivel** o mapa de contorno.

> **Intuición económica:** En microeconomía, las curvas de nivel de la función de utilidad `$U(x, y) = u_0$` se denominan **curvas de indiferencia**, mientras que las curvas de nivel de la función de producción `$Q(K, L) = q_0$` se llaman **isocuantas**. Cuanto más juntas aparecen las curvas de nivel para incrementos iguales de `$k$`, más empinada es la superficie en esa zona.

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 13.1.1 y 13.1.6). Panel doble. Panel izquierdo: superficie 3D de la función Cobb-Douglas `$Q(K, L) = 10 K^{0.5}L^{0.5}$` sobre `$K, L \in [0, 10]$` cortada por planos horizontales `$Q = 20, 40, 60$`. Panel derecho: proyección en el plano `$KL$` mostrando las isocuantas hiperbólicas etiquetadas con sus niveles `$Q$`.

### Paso 2: Límites Multivariables (Inexistencia por Trayectorias y Existencia Polar)

En una variable solo existen dos direcciones para acercarse a un punto (izquierda y derecha). En `$\mathbb{R}^2$`, existen **infinitas trayectorias** hacia `$(a, b)$`: rectas `$y = mx$`, parábolas `$y = kx^2$`, curvas cúbicas, etc. Para que `$\lim_{(x,y)\to(a,b)} f(x, y) = L$` exista, debe dar el **mismo valor `$L$`** por absolutamente todas ellas.

**Ejemplo resuelto paso a paso (inexistencia vs. existencia en `$(0, 0)$`):**
1. **Inexistencia de `$\lim_{(x,y)\to(0,0)} \frac{x^2 y}{x^4 + y^2}$`:**
   - Por cualquier recta `$y = mx$`:
     $$
     \lim_{x\to 0} \frac{x^2(mx)}{x^4 + m^2x^2} = \lim_{x\to 0} \frac{mx}{x^2 + m^2} = 0 \quad (\text{para } m \neq 0).
     $$
   - Por la trayectoria parabólica `$y = x^2$`:
     $$
     \lim_{x\to 0} \frac{x^2(x^2)}{x^4 + (x^2)^2} = \lim_{x\to 0} \frac{x^4}{2x^4} = \frac{1}{2} \neq 0.
     $$
   - Como dos trayectorias arrojan límites distintos (`$0 \neq \frac{1}{2}$`), **el límite no existe**.
2. **Existencia en polares de `$\lim_{(x,y)\to(0,0)} \frac{x^3 + y^3}{x^2 + y^2}$`:**
   - Sustituyendo `$x = r\cos\theta$`, `$y = r\sin\theta$` con `$r \to 0^+$`:
     $$
     \lim_{r\to 0^+} \frac{r^3(\cos^3\theta + \sin^3\theta)}{r^2} = \lim_{r\to 0^+} r(\cos^3\theta + \sin^3\theta) = 0,
     $$
     ya que `$\lvert \cos^3\theta + \sin^3\theta \rvert \le 2$` está acotado para todo `$\theta$`.

> **Error común:** Concluir que el límite existe tras verificar únicamente los ejes `$x = 0$` y `$y = 0$` o solo rectas `$y = mx$`. Como muestra el primer ejemplo, una función puede valer cero sobre **todas** las rectas que pasan por el origen y aun así no tener límite por culpa de una parábola `$y = x^2$`.

> **Espacio para gráfica 2:** (Basada en Zill y Wright, Fig. 13.2.2). Mapa del plano `$xy$` alrededor de `$(0, 0)$` mostrando varias rectas `$y = mx$` (donde la función tiende a `$0$`) frente a la parábola `$y = x^2$` (donde la función se mantiene en `$\frac{1}{2}$`), ilustrando la discontinuidad esencial en el origen.

### Simulador Interactivo: Curvas de Nivel e Isocuantas

Explora en el primer panel las curvas de nivel $U(x,y) = x^\alpha y^{1-\alpha}$ al variar la elasticidad $\alpha$:

<eco-lab model="lagrange-curvas-nivel" layout="3"></eco-lab>

## Mini-glosario

- **Curva de nivel:** Proyección en `$\mathbb{R}^2$` de los puntos `$(x, y)$` con igual altura `$f(x, y) = k$`.
- **Isocuanta:** Curva de nivel de una función de producción `$Q(K, L) = q_0$` que muestra combinaciones de insumos con igual producto.
- **Criterio de trayectorias:** Método para refutar la existencia de un límite multivariable hallando dos caminos hacia `$(a, b)$` con límites distintos.

> **Siguiente paso:** En la [Clase 08B: Derivadas Parciales, Cadena, Implícita y Gradiente](/cursos/matematicas-ii/matematicas-ii-08b-clase-12-derivadas-parciales-cadena-y-gradiente) medimos tasas de cambio direccionales, productividad marginal y la Tasa Marginal de Sustitución Técnica (`$\text{TMST}$`).
