# Guía Maestra para el Agente Generador de Clases (Ecoudea)

Esta guía define el estándar obligatorio de **profundidad pedagógica, estructura y formato** para crear o reescribir clases en Ecoudea (Teoría de Juegos, Microeconomía, Macroeconomía, Economía Clásica, Estadística y Matemáticas).

## 1. Estándar de profundidad (Prohibido el "resumen de 4 segundos")

Una clase universitaria completa **no puede ser un resumen superficial de 60–90 líneas**. Cada clase teórica debe tener una extensión mínima orientativa de **220 a 450 líneas** (aprox. **1,800 a 3,500 palabras**) con desarrollo completo de definiciones, derivaciones y ejercicios.

### Estructura obligatoria de 6 bloques por clase

1. **Conexión previa (*Recorderis*) e intuición del problema (15–25 líneas)**
   - Enlazar la clase anterior con `[Tema](/cursos/<curso>/<clase> "Recorderis breve")`.
   - Plantear el problema económico o matemático concreto antes de introducir la notación formal.
2. **Desarrollo teórico y formulación matemática rigurosa (60–120 líneas)**
   - Explicar cada símbolo, supuesto y restricción con claridad (por qué existe cada hipótesis y qué pasa si falla).
   - Usar bloques `:::definicion Título` ... `:::` para definiciones y teoremas clave.
3. **Derivación / demostración paso a paso (desplegable o explícita)**
   - No saltar pasos algebraicos ni de cálculo. Si la demostración es extensa, envolverla en `<button id="Show1" class="btn btn-secondary">Mostrar Demostración</button>` ... `<main id="botoncito1">...</main>`.
4. **Ejemplo numérico completo resuelto paso a paso (50–90 líneas)**
   - Resolver un caso concreto de principio a fin (matrices de pagos, árboles en forma extensiva, Lagrangianos, regresiones o sistemas de precios) mostrando cada sustitución numérica.
5. **Ejercicio estilo parcial con solución oculta + Errores frecuentes (50–80 líneas)**
   - Incluir al menos **1 ejercicio tipo examen** con `<button id="Show2" ...>Mostrar Ejercicio</button>` y solución detallada paso a paso.
   - Cerrar con una sección de **Errores frecuentes** en parciales.
6. **Apoyo visual integrado en la teoría (pueden ser varias figuras), vocabulario y referencias**
   - **Ubicación:** las figuras SVG o laboratorios `<eco-lab>` deben ir **justo en el momento en que se explica la teoría o el ejemplo correspondiente** (nunca relegadas todas al final de la clase), y una misma clase puede tener **varias gráficas** si aborda varios conceptos visuales.
   - **Rol del agente generador vs. agente local:** el agente generador **no** dibuja ni crea los archivos SVG; en su lugar, inserta en el punto exacto del `.md` una especificación clara de la gráfica pendiente para que el agente local la construya con `figures/` (`light`/`dark`):

```markdown
<!-- FIGURA_PENDIENTE
id: nombre-kebab-case
titulo: Título breve y caption didáctico (con $LaTeX$ si aplica)
que_muestra: Qué curvas, nodos, equilibrios, áreas o ejes deben aparecer y qué idea central ilustra
ejemplo_o_datos: Valores numéricos o ecuaciones exactas de la clase para graficar
-->
```

   - **Coherencia estricta texto ↔ figura:** los nombres de estrategias ($A, B, C$ vs. $I, D$), jugadores, ejes y pagos numéricos descritos en el texto o en las tablas deben coincidir **exactamente** con los de la figura asociada (nunca reciclar otro ejemplo numérico distinto al del diagrama).
   - Usar `<Def title="..." text="...">término</Def>` para conceptos auxiliares y cerrar con referencias reales.

---

## 2. Estilo didáctico

- **Tono:** claro, riguroso y cercano; explicar el *por qué* detrás de cada ecuación, evitando tanto el tono robótico telegráfico (listas secas sin explicación) como el exceso de coloquialismos sin desarrollo matemático.
- **Conexiones entre clases:** usar enlaces *Recorderis* `[concepto](/cursos/<curso>/<clase> "Recorderis breve")` en lugar de URLs absolutas.

---

## 3. Reglas estrictas de formato Markdown y KaTeX

1. **Cero backticks en fórmulas:**
   - Escribir `$x$` directamente (nunca `` `$x$` `` ni `` `($x$)` `` ni `` `$p_1$, ` ``).
   - **Prohibido** envolver bloques `$$...$$` con líneas que contengan `` ` `` suelto.
2. **Paréntesis y espaciado:**
   - No dejar espacios internos junto a paréntesis: escribir `($x$)`, no `( $x$ )`.
   - Si una fórmula lleva paréntesis grandes o fracciones (`\frac`, `\left( ... \right)`), mantenerlos dentro de `$...$` o en bloque display `$$...$$` para evitar saltos de línea incómodos.
3. **Delimitadores display `$$`:**
   - `$$` siempre solo en su propia línea, con línea en blanco antes y después (y respetando la indentación de 3–4 espacios si pertenece a un ítem de lista).
4. **Precios y `$` literales:**
   - En prosa usar `\$900` sin backticks ni `$` de cierre; dentro de `<pre>` usar `&#36;`.
5. **Validación obligatoria antes de entregar:**
   ```bash
   npm run content:fix && npm run build && npm run check:math
   ```
   Debe terminar con `[math] OK: cero fórmulas rotas en el sitio construido.`
