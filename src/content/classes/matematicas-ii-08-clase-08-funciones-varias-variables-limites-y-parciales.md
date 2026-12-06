---
title: "Clase 08: Funciones de Varias Variables, Límites y Derivadas Parciales"
course: "matematicas-ii"
order: 8
classType: "clase"
description: "Dominios, curvas de nivel e isocuantas, límites multivariables, derivadas parciales, regla de la cadena, derivación implícita, gradiente y derivada direccional."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-7"
math: true
interactive: true
unit: "Unidad 4: Varias Variables"
---

## Motivación y Puente Conceptual

> **Conexión previa:** En la [Clase 07](/cursos/matematicas-ii/matematicas-ii-07-clase-07-ecuaciones-diferenciales-y-modelos-exponenciales) cerramos la Unidad 3 con modelos dinámicos de una variable dependiente. Ahora iniciamos la **Unidad 4 —Derivadas para Funciones de Varias Variables—**, indispensable en economía porque la utilidad depende de múltiples bienes `$U(x, y)$` y la producción depende simultáneamente de capital y trabajo `$Q(K, L)$` —Zill & Wright, Cap. 13, Sec. 13.1–13.6—.

## Definición de Variables y Supuestos

- `$z = f(x, y)$`: campo escalar definido sobre un dominio `$D \subseteq \mathbb{R}^2$`.
- `$f_x = \frac{\partial f}{\partial x}$`, `$f_y = \frac{\partial f}{\partial y}$`: derivadas parciales de primer orden.
- `$\nabla f(x, y) = \langle f_x, f_y \rangle$`: vector gradiente en `$\mathbb{R}^2$`.
- `$\mathbf{u} = \langle u_1, u_2 \rangle$`: vector unitario con `$\lVert \mathbf{u} \rVert = 1$`.

## Desarrollo Analítico y Visual

Representamos funciones de dos variables mediante curvas de nivel, evaluamos límites multivariables por trayectorias y coordenadas polares, y construimos derivadas parciales, regla de la cadena y gradientes.

### Paso 1: Dominio, Curvas de Nivel e Isocuantas

El dominio natural de `$f(x, y)$` es la región del plano `$\mathbb{R}^2$` donde la expresión está bien definida —sin divisiones por cero, raíces pares de negativos ni logaritmos de valores no positivos—. Una **curva de nivel** de altura `$c$` es la proyección en el plano `$xy$` del corte horizontal `$f(x, y) = c$`.

> **Intuición económica:** En microeconomía, las curvas de nivel de la función de utilidad `$U(x, y) = c$` son las **curvas de indiferencia**, mientras que las curvas de nivel de una función de producción `$Q(K, L) = q_0$` son las **isocuantas**. El mapa de contorno permite visualizar decisiones óptimas en 2D sin perder información de la superficie 3D.

> **Espacio para gráfica 1:** Gráfica dual en `style.py` basada en Zill & Wright, Fig. 13.1.1 y Fig. 13.1.6. Panel izquierdo: superficie 3D de una función de producción Cobb-Douglas `$Q(K, L) = 10 K^{0.5} L^{0.5}$` sobre `$K, L \in [0, 10]$` con planos horizontales de corte en `$Q = 20, 40, 60$`. Panel derecho: proyección en el plano `$KL$` mostrando las isocuantas hiperbólicas etiquetadas con sus niveles `$Q$` y flechas indicando la dirección de mayor producción.

### Paso 2: Límites y Continuidad en Varias Variables

Para que exista `$\lim_{(x,y)\to(a,b)} f(x, y) = L$`, el valor debe aproximarse a `$L$` a lo largo de **toda trayectoria posible** hacia `$(a, b)$`. Si dos trayectorias —por ejemplo `$y = 0$` frente a `$y = mx$` o `$y = x^2$`— producen límites distintos, el límite **no existe**.

Para demostrar que un límite sí existe cerca de `$(0, 0)$`, suelen usarse coordenadas polares `$x = r\cos\theta$`, `$y = r\sin\theta$` haciendo `$r \to 0^+$` independientemente de `$\theta$`:

$$
\lim_{(x,y)\to(0,0)} \frac{x^3 + y^3}{x^2 + y^2} = \lim_{r\to 0^+} \frac{r^3(\cos^3\theta + \sin^3\theta)}{r^2} = \lim_{r\to 0^+} r(\cos^3\theta + \sin^3\theta) = 0.
$$

> **Common misconception:** Creer que probar el límite sobre los dos ejes (`$x = 0$` y `$y = 0$`) basta para garantizar la existencia del límite multivariable. Funciones como `$\frac{xy}{x^2 + y^2}$` dan `0` sobre ambos ejes pero dan `$\frac{1}{2}$` sobre la diagonal `$y = x$`, por lo que su límite en `$(0, 0)$` no existe —Zill & Wright, Fig. 13.2.2—.

### Paso 3: Derivadas Parciales, Regla de la Cadena y Derivación Implícita

La **derivada parcial** `$f_x(x, y)$` mide la razón de cambio instantánea de `$f$` respecto a `$x$` manteniendo `$y$` constante —*ceteris paribus*—. Por el **Teorema de Clairaut**, si las derivadas mixtas `$f_{xy}$` y `$f_{yx}$` son continuas en una región abierta, entonces `$f_{xy} = f_{yx}$`.

Cuando `$z = f(x, y)$` depende de variables intermedias `$x = g(t)$` y `$y = h(t)$`, la **regla de la cadena** suma las contribuciones de cada rama del diagrama de árbol —Zill & Wright, Fig. 13.5.1—:

$$
\frac{dz}{dt} = \frac{\partial z}{\partial x}\frac{dx}{dt} + \frac{\partial z}{\partial y}\frac{dy}{dt}.
$$

Si una ecuación `$F(x, y, z) = 0$` define implícitamente a `$z$` como función de `$x$` y `$y$`, la **derivación parcial implícita** permite hallar sus parciales sin despejar `$z$`:

$$
\frac{\partial z}{\partial x} = -\frac{F_x}{F_z}, \qquad \frac{\partial z}{\partial y} = -\frac{F_y}{F_z}, \qquad F_z \neq 0.
$$

> **Intuición económica:** La derivada parcial `$\frac{\partial Q}{\partial L}$` es la **productividad marginal del trabajo** manteniendo el capital fijo. Además, sobre una isocuanta `$F(K, L) = Q(K, L) - q_0 = 0$`, la fórmula implícita entrega inmediatamente la **Tasa Marginal de Sustitución Técnica**: `$\text{TMST} = -\frac{dK}{dL} = \frac{Q_L}{Q_K}$`.

### Paso 4: Gradiente y Derivada Direccional

Para una función diferenciable `$f(x, y)$`, la tasa de cambio en la dirección de un vector unitario `$\mathbf{u} = \langle u_1, u_2 \rangle$` es la **derivada direccional**:

$$
D_{\mathbf{u}} f(x, y) = \nabla f(x, y) \cdot \mathbf{u} = f_x(x, y)u_1 + f_y(x, y)u_2 = \lVert \nabla f \rVert \cos\theta.
$$

De esta identidad geométrica —Zill & Wright, Sec. 13.6— se desprenden tres propiedades esenciales del vector gradiente `$\nabla f$`:

1. `$D_{\mathbf{u}}f$` alcanza su **valor máximo** `$\lVert \nabla f \rVert$` cuando `$\mathbf{u}$` apunta en la misma dirección que `$\nabla f$` (`$\theta = 0$`).
2. `$D_{\mathbf{u}}f$` alcanza su **valor mínimo** `$-\lVert \nabla f \rVert$` en la dirección opuesta `$-\nabla f$` (`$\theta = \pi$`).
3. `$\nabla f(x_0, y_0)$` es siempre **ortogonal** a la curva de nivel `$f(x, y) = c$` que pasa por `$(x_0, y_0)$`.

> **Espacio para gráfica 2:** Gráfica en `style.py` basada en Zill & Wright, Fig. 13.6.2 y Fig. 13.7.1. Mostrar tres curvas de nivel concéntricas de `$f(x, y) = x^2 + 2y^2$` en gris/azul, un punto `$P_0 = (2, 1)$` sobre la elipse `$f = 6$`, el vector gradiente `$\nabla f(2, 1) = \langle 4, 4 \rangle$` perpendicular a la tangente de la curva de nivel en `rojo`, y un vector unitario arbitrario `$\mathbf{u}$` formando ángulo `$\theta$` con `$\nabla f$` en `verde`.


### Simulador Interactivo: Curvas de Nivel, Isocuantas y Gradiente

Modifica $\alpha$, el presupuesto $M$ y el precio $p_x$ para inspeccionar las curvas de nivel y la ortogonalidad del gradiente $\nabla U$:

<eco-lab model="lagrange-curvas-nivel" layout="3"></eco-lab>

## Mini-glosario

- **Curva de nivel**: conjunto de puntos `$(x, y)$` donde `$f(x, y) = c$`; en economía equivale a curvas de indiferencia o isocuantas.
- **Derivada parcial**: razón de cambio de `$f$` respecto a una variable manteniendo constantes todas las demás —principio *ceteris paribus*—.
- **Vector gradiente**: vector `$\nabla f = \langle f_x, f_y \rangle$` que apunta en la dirección de máximo crecimiento de `$f$` y es normal a la curva de nivel.

> **What's next:** En la [Clase 09](/cursos/matematicas-ii/matematicas-ii-09-clase-09-extremos-multivariables-y-multiplicadores-de-lagrange) completamos el curso analizando los extremos locales con el criterio del Hessiano y resolviendo optimización económica restringida mediante **multiplicadores de Lagrange**.
