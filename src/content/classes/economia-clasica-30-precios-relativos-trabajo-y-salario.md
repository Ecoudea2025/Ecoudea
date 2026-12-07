---
title: "Clase 03: Precios Relativos, Sistemas Matriciales, Trabajo y Salario"
course: "economia-clasica"
order: 30
classType: "clase"
description: "Precios relativos y absolutos, ausencia del dinero, formas matriciales del sistema de precios, homogenización del trabajo y salario natural."
bloom: "entender, aplicar, analizar"
prerequisites: "economia-clasica-2"
math: true
unit: "Módulo II: Formalización Matricial y Dinámica Clásica"
---

# Precios Relativos, Sistemas Matriciales, Trabajo y Salario

## Motivación y Puente Conceptual

> **Conexión previa:** En la **Clase 2** demostramos cómo calcular físicamente el excedente social mediante `$\mathbf{E} = \mathbf{y}[\mathbf{I}-\mathbf{B}]$`. Sin embargo, en una economía capitalista descentralizada ese excedente no se reparte en quintales de trigo ni toneladas de hierro, sino mediante derechos de compra expresados en precios y tasas de rentabilidad (Bolaños, 2012).

Cuando los capitalistas venden sus productos en el mercado, deben recuperar el valor de los insumos gastados y de los salarios adelantados, y obtener además una **ganancia** proporcional al capital invertido. Para formalizar este mecanismo distributivo sin confundir el valor real con las fluctuaciones nominales de la moneda, la economía clásica parte del estudio de los **precios relativos**, define rigurosamente qué entiende por trabajo asalariado homogéneo y por salario natural de subsistencia, y construye distintas formulaciones matriciales del sistema de precios que conectan directamente a Adam Smith, David Ricardo y Piero Sraffa en una misma arquitectura analítica coherente y verificable.

## Precios Relativos, Numerario y Ausencia del Dinero

En un sistema con `$n$` mercancías existen `$n(n-1)/2$` relaciones bilaterales de intercambio. Al elegir un bien cualquiera como **numerario** (patrón de medida), basta determinar `$n-1$` **precios relativos** `$p_{ij} = p_i / p_j$`, que expresan cuántas unidades del numerario `$j$` equivalen a una unidad del bien `$i$`. Por el contrario, el **precio absoluto** o monetario expresa cuántas unidades del medio de pago socialmente aceptado (dinero) compran una unidad del bien.

¿Por qué tanto los clásicos como los neoclásicos excluyen el dinero al iniciar su teoría del valor? (Bolaños, 2012) identifica tres razones históricas y metodológicas:

1. **Rechazo al mercantilismo:** Para Smith, la riqueza real no es el stock de oro y plata acumulado, sino el flujo anual de bienes producidos gracias a la división del trabajo; la moneda es solo "la gran rueda de la circulación" (smith1958).
2. **Inestabilidad nominal:** Las inflaciones causadas por la afluencia de metales coloniales impedían medir variaciones reales de riqueza en dinero.
3. **Autonomía de las leyes económicas:** Los clásicos asociaban la moneda con la voluntad política arbitraria del soberano; excluirla permitía estudiar el mercado en su "estado natural" mediante el **análisis real** (schumpeter1994).

Solo en una etapa posterior se reintegra el dinero de forma instrumental para superar la doble coincidencia de deseos del trueque directo y los altos costos del trueque indirecto.

> **Error común:** Creer que el precio absoluto del numerario es siempre `$(1)$`. Esto solo ocurre cuando el bien numerario coincide con el dinero mercancía (como el patrón oro). Si el medio de pago es fiduciario (papel moneda), un mismo vector de precios relativos es compatible con infinitos niveles de precios absolutos proporcionales.

## Despliegue Matricial del Sistema de Precios

Definimos las variables de valor para `$i = 1, \dots, n$`:

- `$p_i > 0$`: precio del bien `$i$` —el vector columna de precios es `$\mathbf{p} = [p_1, p_2, \dots, p_n]^T$`, .
- `$r_i$`: tasa de ganancia del sector `$i$`, definida como la razón entre ganancia unitaria `$m_i$` y capital unitario invertido; en matriz diagonal se denota `$\hat{\mathbf{r}} = \operatorname{diag}(r_1, \dots, r_n)$`.
- `$r$`: tasa de ganancia uniforme de equilibrio `($r_1 = r_2 = \dots = r_n = r$)`.
- `$w = \mathbf{s}\mathbf{p}$`: tasa de salario natural igual al costo de la canasta de subsistencia.

### Forma 1: Sistema de Precios de Desequilibrio (de Mercado)

Cuando las tasas de ganancia difieren entre industrias `($r_i \neq r_j$)`, la economía se encuentra en una **situación de mercado o desequilibrio**. Para cada sector `$i$`, el valor del capital adelantado (insumos más subsistencias) multiplicado por `$(1+r_i)$` iguala el precio de venta:

$$
\begin{align*}
(b_{i1}p_1 + b_{i2}p_2 + \dots + b_{in}p_n)(1 + r_i) &= p_i \qquad \forall i = 1, \dots, n \\
(\mathbf{I} + \hat{\mathbf{r}})\mathbf{B}\mathbf{p} &= \mathbf{p} \\tag{ec30-1}
\end{align*}
$$

El sistema (1) posee `$n$` ecuaciones y `$2n-1$` incógnitas,`$n-1$` precios relativos y `$n$` tasas sectoriales de ganancia—, por lo que es **subdeterminado**: requiere ecuaciones adicionales de oferta y demanda de mercado para cerrar el desequilibrio.

### Forma 2: Forma Ricardiana Pura (Equilibrio)

Al imponer la condición clásica de equilibrio —uniformidad de la tasa de ganancia en toda la economía, `$\hat{\mathbf{r}} = r\mathbf{I}$`, los capitalistas carecen de incentivos para migrar entre sectores y se establecen los **precios naturales o de producción**:

$$
\begin{align*}
\mathbf{B}\mathbf{p}(1 + r) &= \mathbf{p} \\tag{ec30-2}
\end{align*}
$$

Esta formulación se denomina **forma ricardiana** porque los salarios están integrados en el capital adelantado al inicio del período. El sistema (2) tiene `$n$` ecuaciones y `$n$` incógnitas,`$n-1$` precios relativos y `$r$`, determinando simultáneamente precios y rentabilidad en función de la matriz sociotécnica `$\mathbf{B}$` (sraffa1966).

### Forma 3: Desagregación Salarial `($\mathbf{A}\mathbf{p} + \mathbf{l}w$)`

Como `$\mathbf{B} = \mathbf{A} + \mathbf{l}\mathbf{s}$` y `$w = \mathbf{s}\mathbf{p}$`, podemos sustituir en (2) para separar explícitamente el capital material del capital salarial:

$$
\begin{align*}
(\mathbf{A} + \mathbf{l}\mathbf{s})\mathbf{p}(1 + r) &= \mathbf{p} \\
(\mathbf{A}\mathbf{p} + \mathbf{l}(\mathbf{s}\mathbf{p}))(1 + r) &= \mathbf{p} \\
(\mathbf{A}\mathbf{p} + \mathbf{l}w)(1 + r) &= \mathbf{p} \\tag{ec30-3}
\end{align*}
$$

### Ejemplo Numérico: Equilibrio vs. Desequilibrio (Ejemplo 6 de Sraffa-Bolaños)

Sea el sistema de trigo (bien 1) y hierro (bien 2) con matriz sociotécnica:

$$
\begin{align*}
\mathbf{B} =
\begin{bmatrix}
\frac{56}{115} & \frac{12}{575} \\
6 & \frac{2}{5}
\end{bmatrix} \\tag{ec30-4}
\end{align*}
$$

Tomando el trigo como numerario,`$p_1 = 1$`, `$p_2 = p_{21}$`, el sistema de equilibrio `$\mathbf{B}\mathbf{p}(1+r) = \mathbf{p}$` se escribe:

$$
\begin{align*}
\left(\frac{56}{115} + \frac{12}{575}p_{21}\right)(1 + r) &= 1 \\
\left(6 + \frac{2}{5}p_{21}\right)(1 + r) &= p_{21} \\tag{ec30-5}
\end{align*}
$$

| Escenario de Mercado | Precio Relativo `($p_{21}$)` | Tasa Trigo `($r_1$)` | Tasa Hierro `($r_2$)` | Dinámica Competitiva |
| :--- | :--- | :--- | :--- | :--- |
| **Desequilibrio 1** | `$p_{21} = 10.00$` | `$43.75\%$` | `$0.00\%$` | Sale capital del hierro hacia el trigo; baja oferta de hierro y sube `$p_{21}$` |
| **Equilibrio clásico** | `$p_{21} = 15.00$` | `$25.00\%$` | `$25.00\%$` | Rentabilidad uniforme; reposición exacta y ausencia de migración de capital |
| **Desequilibrio 2** | `$p_{21} = 24.58$` | `$0.00\%$` | `$55.26\%$` | Sale capital del trigo hacia el hierro; sube oferta de hierro y cae `$p_{21}$` |

> **Intuición económica:** Cuando el precio relativo del hierro es `$p_{21} = 10$`, los productores de trigo se apropian de la totalidad del excedente,`$175$` unidades de trigo— y los metalúrgicos apenas cubren costos. La competencia entre capitalistas en busca de mayor rentabilidad actúa como mecanismo corrector que empuja al sistema hacia `$p_{21} = 15$` y `$r = 25\%$`.

## Definición Económica del Trabajo y Homogenización

En la economía clásica, el **trabajo** no es cualquier esfuerzo físico humano, sino exclusivamente la actividad productora de bienes remunerada mediante **salario** (`trabajo asalariado`). Quedan fuera del campo analítico las labores domésticas o informales no asalariadas (Smith, 1958; Bolaños, 2012). Asimismo, la **división técnica del trabajo** (cooperación planificada dentro de la fábrica) se distingue de la **división social del trabajo** (interdependencia involuntaria entre industrias mediada por el mercado).

Dado que los trabajos concretos son heterogéneos (un ingeniero metalúrgico y un jornalero agrícola no realizan la misma labor), no pueden sumarse directamente. Los clásicos resuelven este problema mediante la **homogenización por la escala salarial**: suponiendo que las proporciones salariales `$w_i / w_j$` son estables y conocidas exógenamente antes de los precios (Ricardo, 1959; Garegnani, 1984), la cantidad de trabajo homogéneo `$L_i$` asignada al sector `$i$` dentro de una jornada social total `$L = \sum_{i=1}^n L_i$` se calcula como la fracción de la masa salarial total `$W$` pagada en dicho sector:

$$
\begin{align*}
L_i = \frac{W_i}{W}L = \frac{\eta_i w_i}{\sum_{k=1}^n \eta_k w_k} L = \frac{\eta_i \left(\frac{w_i}{w_j}\right)}{\sum_{k=1}^n \eta_k \left(\frac{w_k}{w_j}\right)} L \\tag{ec30-6}
\end{align*}
$$

donde `$\eta_i$` es el número de trabajadores concretos del sector `$i$`. Por ejemplo, si `$\eta_1 = 50.000$` agrícolas, `$\eta_2 = 10.000$` metalúrgicos y `$w_2 / w_1 = 2$`, el sector agrícola absorbe `$L_1 = \frac{50.000(0.5)}{50.000(0.5)+10.000(1)}L = \frac{5}{7}L$` y el metalúrgico `$L_2 = \frac{2}{7}L$`. Si `$L = 140.000$`, resultan exactamente `$L_1 = 100.000$` y `$L_2 = 40.000$` del Ejemplo 2.

> **Advertencia metodológica:** El trabajo homogéneo clásico `$L_i$` no es una magnitud física o fisiológica (calorías o energía), sino una categoría puramente económica que mide el peso relativo del capital salarial de cada sector (Bolaños, 2012).

## Teoría Clásica del Salario

Para Smith y Ricardo, el trabajo no es una mercancía producida por capitalistas y, por ende, en sentido estricto **no existe un mercado de trabajo** en la teoría clásica. El **salario natural** es un ingreso que expresa el derecho social del trabajador a subsistir y reproducir su familia, fijado en una disputa asimétrica donde los patronos tienen mayor poder de resistencia (smith1958).

Tres propiedades definen el salario clásico frente al neoclásico:

1. Es la canasta física normal `$\mathbf{s} = [s_1, \dots, s_n]$` (alimentos, vestido, vivienda y comodidades determinadas por hábitos y costumbres históricas) la que determina el ingreso `$w = \mathbf{s}\mathbf{p}$`, y no al revés (ricardo1959).
2. Las fluctuaciones de los precios de los bienes salariales no reducen el consumo real normal del trabajador,`$\mathbf{s}$` permanece intacto—, sino que comprimen la tasa de ganancia de los capitalistas.
3. El salario tiene determinación extraeconómica (fisiológica, social e institucional), separada de las leyes que rigen los precios de las mercancías.

> **Intuición económica:** Si una mala cosecha encarece el trigo, el salario nominal `$w = \mathbf{s}\mathbf{p}$` debe subir para que el trabajador siga comiendo su canasta `$\mathbf{s}$`. Quien absorbe ese golpe distributivo es el capitalista mediante una caída en `$r$`.

## Mini-glosario

- **Numerario:** Mercancía o canasta elegida como unidad de cuenta para expresar los precios relativos del resto de bienes.
- **Precio de mercado:** Precio efectivo de desequilibrio vigente en un período dado que genera tasas de beneficio desiguales entre sectores.
- **Forma ricardiana del sistema de precios:** Ecuación matricial `$\mathbf{B}\mathbf{p}(1+r)=\mathbf{p}$` donde los salarios hacen parte del capital adelantado.
- **Trabajo homogéneo:** Medida económica uniforme obtenida al ponderar los trabajos concretos por su estructura salarial relativa.
- **Salario natural:** Valor de la canasta física de subsistencia normal determinada por factores fisiológicos, sociales e institucionales.

> **Siguiente paso:** Con las herramientas matriciales y conceptuales ya listas, en la **Clase 4** iniciaremos el recorrido histórico-analítico por las teorías de los precios naturales estudiando la propuesta pionera de **Adam Smith** (trabajo comandado y teoría de los componentes) y su crisis lógica por circularidad.
