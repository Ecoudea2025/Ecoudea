---
title: "Clase 20: Diferenciación Conceptual IV (Asimetría y Spence)"
course: "microeconomia-ii"
order: 24
classType: "clase"
description: "Diferencia entre selección adversa (ex ante) y riesgo moral (ex post), Akerlof, señalización de Spence y screening de Rothschild-Stiglitz."
math: true
interactive: true
unit: "Unidad 6: Información Asimétrica"
bloom: [entender, aplicar, analizar]
conceptos: ["Selección adversa", "Riesgo moral", "Señalización"]
---

## Selección adversa frente a riesgo moral: cuándo ocurre la asimetría

> **Conexión previa:** En la Unidad 5 todos los agentes conocían las probabilidades objetivas. En esta Unidad 6 levantamos el último supuesto del equilibrio general: la **información simétrica**. Cuando una parte sabe algo relevante que la otra ignora, el contrato completo colapsa y surge la relación Principal-Agente.

Antes de plantear ecuaciones, es indispensable separar los dos problemas clásicos de la información asimétrica según el momento temporal en que surge la ocultación:

| Dimensión | Selección Adversa (Tipo oculto) | Riesgo Moral (Acción oculta) |
| :--- | :--- | :--- |
| **Momento temporal** | **Ex ante** (antes de firmar el contrato) | **Ex post** (después de firmar el contrato) |
| **Qué desconoce el Principal** | Una **característica intrínseca** del Agente | El **esfuerzo o conducta** del Agente |
| **Ejemplos clásicos** | Autos usados (Akerlof), salud del asegurado | Conductor imprudente, trabajador sin supervisión |
| **Solución de mercado** | Señalización (*signaling*) o cribado (*screening*) | Contratos con incentivos (salario variable, franquicia) |

## El mercado de los limones (Akerlof) y *screening* (Rothschild-Stiglitz)

En 1970, George Akerlof mostró qué pasa cuando los vendedores de autos usados conocen la calidad real (buenos o "limones") y los compradores solo conocen la calidad promedio (Akerlof, 1970). Si un comprador ofrece el precio promedio, los dueños de autos de alta calidad se retiran del mercado porque su auto vale más que ese promedio. Al retirarse los buenos autos, la calidad promedio restante cae, el precio vuelve a bajar y el mercado puede colapsar por completo dejando solo limones.

Para evitar este colapso existen dos respuestas estratégicas:
1. **Señalización (*signaling*, parte informada actúa primero):** El Agente informado realiza una acción costosa y observable para revelar su tipo (Michael Spence, 1973).
2. **Cribado (*screening*, parte desinformada actúa primero):** El Principal ofrece un **menú de contratos** diseñado para que cada tipo de agente se autoseleccione (Rothschild y Stiglitz, 1976). En seguros médicos o vehiculares, la aseguradora ofrece una póliza cara con cobertura total (que eligen los de alto riesgo) y una póliza barata con deducible alto (que eligen los de bajo riesgo). Si los de bajo riesgo son mayoría, puede no existir un equilibrio agrupador (*pooling*).

## Modelo formal de señalización de Spence y equilibrio separador

Supongamos dos tipos de trabajadores: productividad alta `$(y_H = 25)$` y productividad baja `$(y_L = 10)$`. Un diploma universitario `$e$` no aumenta la productividad (en el modelo puro de señalización), pero cuesta más esfuerzo a quien tiene menor productividad: `$c_L(e) = 3 e$` y `$c_H(e) = 1.5 e$` (condición de cruce único o *single-crossing*: `$c_H'(e) < c_L'(e)$`, respectivamente).

<figure class="eco-figure">
  <img src="/assets/figures/microeconomia-ii/spence-equilibrio-separador-light.svg" alt="Equilibrio separador en el modelo de Spence" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/microeconomia-ii/spence-equilibrio-separador-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <figcaption>Figura: Equilibrio separador en el modelo de Spence.</figcaption>
</figure>
Buscamos un **equilibrio separador** donde las empresas pagan `$w = 25$` a quien alcance al menos `$e^*$` años de estudio y `$w = 10$` a quien estudie `$0$`. Para que los dos tipos se separen voluntariamente deben cumplirse dos desigualdades de autoselección:

1. **El tipo bajo no imita al tipo alto:**
   `
   $$
   y_L \ge y_H - c_L e^* \implies 10 \ge 25 - 3 e^* \implies 3 e^* \ge 15 \implies e^* \ge 5 = e_{\min}
   $$
`
2. **El tipo alto sí prefiere estudiar `$e^*$` antes que ganar `$y_L$` sin estudiar:**
   `
   $$
   y_H - c_H e^* \ge y_L \implies 25 - 1.5 e^* \ge 10 \implies 1.5 e^* \le 15 \implies e^* \le 10 = e_{\max}
   $$
`

Por tanto, cualquier nivel de señal `$e^* \in [5, 10]$` sostiene un equilibrio separador. El más eficiente (el de menor desperdicio de señalización, elegido bajo el criterio intuitivo) es `$e^* = e_{\min} = 5$`. Si `$c_H \ge c_L$`, el intervalo se vacía y la separación sería imposible.

> **Espacio para gráfica 1:** Modifica `$y_L, y_H, c_L, c_H$` en el laboratorio interactivo para observar cómo se estrecha o desaparece la banda de equilibrios separadores `$[e_{\min}, e_{\max}]$`.

<eco-lab model="micro2-spence-senalizacion" layout="3"></eco-lab>

> **Error común:** Pensar que el equilibrio separador de Spence es eficiente en el sentido de Pareto porque permite identificar a los mejores trabajadores. En realidad, si la educación `$e^*$` no eleva la productividad, es una señal costosa que destruye recursos; el tipo alto pierde `$1.5(5) = 7.5$` respecto a información simétrica solo para diferenciarse del tipo bajo.

> **Siguiente paso:** En la [Clase 21](/cursos/microeconomia-ii/microeconomia-ii-25-clase-21-riesgo-moral-principal-agente "Recorderis: Clase 21: Riesgo Moral, Principal-Agente y Fudenberg-Tirole") resolveremos el problema formal de **riesgo moral** (acción oculta) en la relación Principal-Agente con el teorema de Grossman-Hart y la reducción de restricciones de Fudenberg-Tirole.

## Mini-glosario

**Equilibrio:** Situación en que las creencias de las empresas sobre la señal se confirman en la práctica (separador o agrupador).

**Señalización:** Inversión observable y más barata para el tipo productivo que permite comunicar calidad privada de forma creíble.

## Referencias

Akerlof, G. A. (1970). The Market for Lemons: Quality Uncertainty and the Market Mechanism. *Quarterly Journal of Economics*, 84(3), 488–500.

Spence, M. (1973). Job Market Signaling. *Quarterly Journal of Economics*, 87(3), 355–374.
