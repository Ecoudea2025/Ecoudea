---
title: "Práctica 02: Taller 2 Resuelto (Oligopolio, Comunes y Farber)"
course: "teoria-de-juegos"
order: 10
classType: "practica"
description: "Solución paso a paso de los 13 problemas del Segundo Taller: pescadores, Cournot discreto y N firmas, Bertrand, bienes públicos, Farber y Trade Wars."
math: true
unit: "Unidad 2: Forma Estratégica y Aplicaciones"
bloom: [aplicar, analizar, evaluar]
conceptos: ["Cournot", "Bertrand diferenciado", "Bienes públicos", "Arbitraje de oferta final"]
---

> **Repaso previo (Recorderis):** Este taller aplica el [Equilibrio de Nash (Clase 05)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-05-equilibrio-nash-puras-mixtas) a estrategias continuas en [Clase 07 (Cournot, Bertrand y Comunes)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-07-cournot-bertrand-comunes) y [Clase 08 (Arbitraje de Oferta Final)](/cursos/teoria-de-juegos/teoria-de-juegos-clase-08-arbitraje-oferta-final-lecturas).

## Del Salón de Clases a la Competencia Imperfecta

Este segundo taller lleva el Equilibrio de Nash al mundo real de las empresas, los recursos compartidos y la negociación laboral. Aquí tienes los 13 problemas oficiales resueltos con claridad y sin saltos algebraicos.

## Problemas 1 a 5: Pescadores, Cournot y Bertrand

**Problema 1 (Pescadores en el lago):** cada pescador $i$ elige horas de pesca $h_i$ con pago $\rho(H) h_i - c(h_i)$, donde $H = \sum h_j$ y $\rho'(H) < 0$.
* **Solución:** en equilibrio de Nash cada pescador iguala su beneficio marginal privado al costo marginal: $\rho(H^*) + h_i^* \rho'(H^*) = c'(h_i^*)$. Como desprecia el efecto negativo sobre los demás pescadores, el esfuerzo total $H^*$ excede al óptimo social eficiente.

**Problema 2 (Cournot discreto en $\{1, 2, 3\}$ ):** si cada firma solo puede elegir $q_i \in \{1, 2, 3\}$, construimos la matriz $3 \times 3$ evaluando ( $a - q_1 - q_2 - c)q_i$ en cada celda y subrayamos las mejores respuestas para ubicar el Equilibrio de Nash discreto.

**Problema 3 (Cournot continuo con $N$ firmas):** demanda $P(Q) = a - bQ$ y costo marginal $c$ simétrico.
* **Solución:** cada firma $i$ maximiza ( $a - b q_i - b Q_{-i} - c)q_i$. La condición de primer orden es $a - 2b q_i - b Q_{-i} - c = 0$. Por simetría $Q_{-i} = (N-1)q^*$, luego:
  $$
  \begin{aligned}
  q_i^* = \frac{a - c}{b(N + 1)}, \qquad Q^* = \frac{N(a - c)}{b(N + 1)}, \qquad P^* = \frac{a + Nc}{N + 1}
  \end{aligned}
  $$
  Cuando $N \to \infty$, $P^* \to c$ y los beneficios convergen a cero.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica2-cournot-n-light.svg" alt="Equilibrio de Cournot con N firmas y convergencia competitiva" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica2-cournot-n-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

**Problema 4 (Bertrand homogéneo y diferenciado):** primero con demanda idéntica y costo $c$, el único equilibrio es $p_1^* = p_2^* = c$. Segundo, con demanda diferenciada $q_i = a - p_i + b p_j$ ($0 < b < 1$):
* **Solución:** maximizando ($p_i - c)(a - p_i + b p_j$), obtenemos la mejor respuesta $p_i^*(p_j) = (a + c + b p_j)/2$. Al igualar $p_1 = p_2 = p^*$, resulta $p^* = (a + c)/(2 - b) > c$.

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica2-bertrand-diferenciado-light.svg" alt="Curvas de mejor respuesta en precios en Bertrand diferenciado" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica2-bertrand-diferenciado-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

**Problema 5 (Cournot restringido a $\{q_m/2, q_c\}$ ):** cuando dos firmas eligen entre producir la mitad del monopolio ($q_m/2$) o la cuota de Cournot ($q_c$), ambas preferirían el cártel conjuntamente, pero desviarse a $q_c$ domina estrictamente a cooperar, reproduciendo un Dilema del Prisionero exacto.

## Problemas 6 a 13: Bienes Públicos, Farber, Pareja y Guerras Comerciales

**Problemas 6 a 9 (Bienes públicos, dotaciones y mecanismo de Lindahl):**
* **Solución:** cuando los agentes contribuyen voluntariamente $g_i$ de su dotación $w_i$ a un bien público $G = \sum g_j$ con utilidad $u_i(x_i, G)$, cada jugador iguala su tasa marginal de sustitución al costo privado ($RMS_i = 1$), ignorando el beneficio externo que genera a los vecinos (**problema del polizón** o *free-rider*). Por tanto, la provisión voluntaria en Equilibrio de Nash es estrictamente inferior a la regla eficiente de Samuelson ($\sum RMS_i = 1$). Un mecanismo de **precios personalizados de Lindahl** asigna cuotas tributarias proporcionales a las valoraciones individuales para implementar la cantidad eficiente.

**Problema 10 (Arbitraje de oferta final de Farber):** con árbitro distribuido Normal ($m, \sigma^2$):
* **Solución:** igualando los incentivos marginales de subir la oferta para ganar el fallo frente al costo esperado en caso de ganar, las ofertas óptimas convergen simétricamente a $w_e^* = m - \sqrt{\pi \sigma^2 / 2}$ y $w_s^* = m + \sqrt{\pi \sigma^2 / 2}$.

**Problema 11 (Relación sentimental):** cada miembro elige esfuerzo $e_i \ge 0$ con utilidad $u_1(e_1, e_2) = e_1(c + e_2 - e_1)$ y $u_2(e_1, e_2) = e_2(c + e_1 - e_2)$, donde $c > 0$.
* **Solución:** derivando $u_1$ respecto a $e_1$ obtenemos $c + e_2 - 2e_1 = 0 \implies e_1^*(e_2) = (c + e_2)/2$. Los esfuerzos son **complementos estratégicos** (si uno le mete ganas, el otro también). Al cruzar las dos rectas simétricas, el equilibrio es $e_1^* = e_2^* = c$, con utilidad $c^2$ cada uno. Si cooperaran maximizando $u_1 + u_2$, elegirían más esfuerzo conjunto!

<figure class="eco-figure">
  <img src="/assets/figures/teoria-de-juegos/practica2-relacion-sentimental-light.svg" alt="Complementariedad estratégica en el modelo de relación sentimental" class="fig-light w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
  <img src="/assets/figures/teoria-de-juegos/practica2-relacion-sentimental-dark.svg" alt="" aria-hidden="true" class="fig-dark w-full h-auto rounded-xl border border-border-subtle" loading="lazy" decoding="async" />
</figure>

**Problemas 12 y 13 (Trade Wars de Harrison y Rutström, 1991):**
* **Solución:** cada país grande fija un arancel óptimo positivo esperando mejorar sus términos de intercambio a costa del socio comercial. Como la represalia es también mejor respuesta del vecino, el Equilibrio de Nash termina en una guerra arancelaria con menor bienestar global que bajo libre comercio, justificando acuerdos vinculantes multilaterales.

## Mini-glosario

* **Problema del polizón:** subprovisión de un bien público causada porque los agentes disfrutan el beneficio sin contribuir al costo total.
* **Precios de Lindahl:** esquema de contribuciones personalizadas iguales a la disposición marginal a pagar de cada individuo por un bien público.
* **Complemento estratégico:** acción cuyo incentivo marginal crece cuando el rival incrementa su propio nivel de acción.

## Referencias

* Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
* Harrison, G. W., y Rutström, E. E. (1991). Trade wars, trade negotiations and applied game theory. *The Economic Journal*, 101(406), 420-435.
