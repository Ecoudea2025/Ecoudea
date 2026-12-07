---
title: "Clase 08B: Derivadas Parciales, Cadena, Implícita y Gradiente"
course: "matematicas-ii"
order: 12
classType: "clase"
description: "Derivadas parciales de primer y segundo orden, Teorema de Clairaut, regla de la cadena con diagramas de árbol, derivación implícita (TMST), gradiente y derivada direccional."
bloom: "entender, aplicar, analizar"
prerequisites: "matematicas-ii-08a"
math: true
interactive: true
unit: "Unidad 4: Varias Variables"
---

## Motivación y Puente Conceptual

> **Conexión previa:** Con el estudio de curvas de nivel y límites en la [Clase 08A](/cursos/matematicas-ii/matematicas-ii-08a-clase-11-varias-variables-curvas-nivel-y-limites), ahora introducimos la diferenciación multivariable para medir productividades marginales (*ceteris paribus*), tasas de sustitución entre insumos y la dirección de máximo crecimiento de una función (Zill y Wright, Sec. 13.3–13.6).

## Definición de Variables y Supuestos

- `$f_x = \frac{\partial f}{\partial x}$`, `$f_y = \frac{\partial f}{\partial y}$`: derivadas parciales de primer orden.
- `$f_{xy}, f_{yx}$`: derivadas parciales mixtas de segundo orden.
- `$\nabla f(x, y) = \langle f_x, f_y \rangle$`: vector gradiente.
- `$\mathbf{u} = \langle u_1, u_2 \rangle$`: vector unitario (`$\lVert \mathbf{u} \rVert = 1$`).

## Desarrollo Analítico y Visual

### Paso 1: Derivadas Parciales y Teorema de Clairaut

La derivada parcial `$f_x(x, y)$` trata a `$y$` como una constante y deriva respecto a `$x$`. Por el **Teorema de Clairaut**, si `$f_{xy}$` y `$f_{yx}$` son continuas en un disco abierto alrededor de `$(a, b)$`, el orden de derivación no altera el resultado: `$f_{xy}(a, b) = f_{yx}(a, b)$`.

### Paso 2: Regla de la Cadena y Derivación Parcial Implícita (`$\text{TMST}$`)

Si `$z = f(x, y)$` depende de `$x = g(t)$` y `$y = h(t)$` (o de dos parámetros `$(s, t)$`), cada rama del diagrama de árbol aporta el producto de las derivadas a lo largo de esa rama:

$$
\frac{dz}{dt} = \frac{\partial z}{\partial x}\frac{dx}{dt} + \frac{\partial z}{\partial y}\frac{dy}{dt} \tag{m2-08b-1}
$$

Si `$F(x, y, z) = 0$` define implícitamente a `$z(x, y)$` (o `$F(K, L) = 0$` sobre una isocuanta define `$K(L)$`), derivar con la regla de la cadena entrega de inmediato:

$$
\frac{\partial z}{\partial x} = -\frac{F_x}{F_z}, \qquad \frac{dK}{dL} = -\frac{Q_L}{Q_K} \implies \text{TMST} = -\frac{dK}{dL} = \frac{Q_L}{Q_K} \tag{m2-08b-2}
$$

> **Intuición económica:** La parcial `$\frac{\partial Q}{\partial L}$` es el **producto marginal del trabajo** manteniendo el capital constante (*ceteris paribus*). A lo largo de una isocuanta, la pendiente negativa `$-\frac{dK}{dL}$` es la **Tasa Marginal de Sustitución Técnica (`$\text{TMST}$`)**: cuántas unidades de capital puede ahorrar la firma al contratar una unidad adicional de trabajo manteniendo constante la producción.

### Paso 3: Gradiente y Derivada Direccional

Para medir la tasa de cambio de `$f(x, y)$` al movernos desde `$(x_0, y_0)$` en la dirección de un vector unitario `$\mathbf{u} = \langle u_1, u_2 \rangle$`, proyectamos el gradiente sobre `$\mathbf{u}$`:

$$
D_{\mathbf{u}} f(x, y) = \nabla f(x, y) \cdot \mathbf{u} = f_x u_1 + f_y u_2 = \lVert \nabla f \rVert \cos\theta \tag{m2-08b-3}
$$

Como `$-1 \le \cos\theta \le 1$`, la derivada direccional alcanza su **máximo** `$\lVert \nabla f \rVert$` en la dirección de `$\nabla f$` (`$\theta = 0$`), su **mínimo** `$-\lVert \nabla f \rVert$` en `$-\nabla f$` (`$\theta = \pi$`), y es nula (`$\theta = \pi/2$`) a lo largo de la tangente a la curva de nivel, demostrando que `$\nabla f$` es **ortogonal a la curva de nivel**.

**Ejemplo resuelto paso a paso (gradiente y derivada direccional):**
Sea `$f(x, y) = x^2 + 2y^2$`. Calculemos `$\nabla f(2, 1)$` y la derivada direccional en la dirección de `$\mathbf{v} = \langle 3, 4 \rangle$`.

1. **Calculamos las parciales y evaluamos en `$(2, 1)$`:**
   $$
   f_x = 2x \implies f_x(2, 1) = 4, \qquad f_y = 4y \implies f_y(2, 1) = 4 \implies \nabla f(2, 1) = \langle 4, 4 \rangle.
   $$

2. **Normalizamos el vector dirección `$\mathbf{v}$`** (paso obligatorio):
   $$
   \lVert \mathbf{v} \rVert = \sqrt{3^2 + 4^2} = 5 \implies \mathbf{u} = \left\langle \frac{3}{5}, \frac{4}{5} \right\rangle.
   $$

3. **Calculamos el producto punto:**
   $$
   D_{\mathbf{u}} f(2, 1) = \langle 4, 4 \rangle \cdot \left\langle \frac{3}{5}, \frac{4}{5} \right\rangle = \frac{12 + 16}{5} = \frac{28}{5} = 5.6.
   $$
   La tasa máxima de crecimiento desde `$(2, 1)$` es `$\lVert \nabla f(2, 1) \rVert = \sqrt{4^2 + 4^2} = 4\sqrt{2} \approx 5.66$`.

> **Error común:** Calcular `$\nabla f \cdot \mathbf{v}$` directamente sin dividir `$\mathbf{v}$` entre su norma `$\lVert \mathbf{v} \rVert$` para convertirlo en vector unitario `$\mathbf{u}$`. Si no se normaliza, el resultado queda escalado artificialmente por `$\lVert \mathbf{v} \rVert$`.

> **Espacio para gráfica 1:** (Basada en Zill y Wright, Fig. 13.5.1). Diagrama de árbol para la regla de la cadena mostrando `$z$` en la raíz, ramas hacia `$x$` y `$y$` etiquetadas con `$\frac{\partial z}{\partial x}$` y `$\frac{\partial z}{\partial y}$`, y ramas inferiores hacia `$t$` etiquetadas con `$\frac{dx}{dt}$` y `$\frac{dy}{dt}$`.

> **Espacio para gráfica 2:** (Basada en Zill y Wright, Fig. 13.6.2 y 13.7.1). Tres elipses de nivel de `$f(x, y) = x^2 + 2y^2$` con el punto `$(2, 1)$` sobre `$f = 6$`, mostrando la recta tangente a la elipse, el vector gradiente `$\nabla f(2, 1) = \langle 4, 4 \rangle$` perpendicular a dicha tangente y el vector unitario `$\mathbf{u} = \langle 3/5, 4/5 \rangle$`.

### Simulador Interactivo: Gradiente Ortogonal y Curvas de Nivel

Observa en el segundo panel cómo el vector gradiente $\nabla U$ se mantiene ortogonal a la curva de nivel en el punto óptimo:

<eco-lab model="lagrange-curvas-nivel" layout="3"></eco-lab>

## Mini-glosario

- **Teorema de Clairaut:** Igualdad de derivadas parciales mixtas (`$f_{xy} = f_{yx}$`) cuando ambas son continuas.
- **Tasa Marginal de Sustitución Técnica (`$\text{TMST}$`):** Cociente `$Q_L / Q_K$` que mide el intercambio de capital por trabajo sobre una isocuanta.
- **Derivada direccional:** Tasa de cambio `$D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}$` en la dirección de un vector unitario `$\mathbf{u}$`.

> **Siguiente paso:** En la [Clase 09: Extremos Multivariables y Multiplicadores de Lagrange](/cursos/matematicas-ii/matematicas-ii-09-clase-09-extremos-multivariables-y-multiplicadores-de-lagrange) cerramos el curso clasificando puntos críticos con el determinante Hessiano y resolviendo optimización restringida.
