"""Static learning content for LearnMate AI.

Everything in this module is deliberately local and deterministic so the
prototype is fully demonstrable without an external AI provider. When a live
model is configured, this library is also used as grounding context.
"""

from __future__ import annotations

from typing import Any

SUBJECTS: dict[str, dict[str, Any]] = {
    "mathematics": {
        "slug": "mathematics",
        "name": "Mathematics",
        "icon": "📐",
        "color": "#6C5CE7",
        "soft_color": "#EEEAFE",
        "tagline": "Build confidence with numbers, shapes and reasoning.",
        "description": (
            "From solving equations to understanding chance, mathematics gives "
            "you a toolkit for thinking clearly and solving real problems."
        ),
        "topics": ["linear-equations", "geometry-basics", "probability-basics"],
    },
    "physics": {
        "slug": "physics",
        "name": "Physics",
        "icon": "⚛️",
        "color": "#0F9B8E",
        "soft_color": "#E3F7F4",
        "tagline": "Understand the rules that shape the physical world.",
        "description": (
            "Explore forces, circuits and light through simple models, everyday "
            "examples and step-by-step problem solving."
        ),
        "topics": ["newtons-laws", "ohm-law", "light-optics"],
    },
    "chemistry": {
        "slug": "chemistry",
        "name": "Chemistry",
        "icon": "🧪",
        "color": "#E17055",
        "soft_color": "#FDEBE5",
        "tagline": "See what matter is made of and how it changes.",
        "description": (
            "Learn how atoms are built, why acids and bases behave differently, "
            "and how to read the language of chemical reactions."
        ),
        "topics": ["atomic-structure", "acids-bases", "chemical-reactions"],
    },
    "biology": {
        "slug": "biology",
        "name": "Biology",
        "icon": "🧬",
        "color": "#2D9C5A",
        "soft_color": "#E5F5EB",
        "tagline": "Discover how living things work, from cells to systems.",
        "description": (
            "Zoom into the building blocks of life and explore how organisms "
            "capture energy, grow and keep themselves running."
        ),
        "topics": ["cell-structure", "photosynthesis", "digestion"],
    },
    "computer-science": {
        "slug": "computer-science",
        "name": "Computer Science",
        "icon": "💻",
        "color": "#2E6BE6",
        "soft_color": "#E7EEFD",
        "tagline": "Learn to think in algorithms and build with code.",
        "description": (
            "Start with Python, understand the data structures behind everyday "
            "apps, and learn how databases answer questions at scale."
        ),
        "topics": ["python-basics", "data-structures", "sql-basics"],
    },
    "english": {
        "slug": "english",
        "name": "English",
        "icon": "✍️",
        "color": "#B45C9C",
        "soft_color": "#F7E9F2",
        "tagline": "Communicate clearly, read deeply and write with purpose.",
        "description": (
            "Strengthen grammar, practise comprehension strategies and learn a "
            "repeatable process for writing clear, well-structured essays."
        ),
        "topics": ["tenses", "comprehension", "essay-writing"],
    },
}

TOPICS: dict[str, dict[str, Any]] = {
    # ------------------------------------------------------------------
    # Mathematics
    # ------------------------------------------------------------------
    "linear-equations": {
        "slug": "linear-equations",
        "subject": "mathematics",
        "title": "Linear Equations",
        "level": "Beginner",
        "minutes": 15,
        "keywords": [
            "linear equation",
            "solve for x",
            "equation",
            "algebra",
            "slope",
            "straight line",
            "variable",
            "balance method",
        ],
        "summary": "Solve equations by keeping both sides balanced and isolate the unknown.",
        "overview": (
            "A **linear equation** is an equation in which every variable has a power of 1. "
            "Its graph is a straight line. Solving one means finding the value of the "
            "variable that makes both sides equal.\n\n"
            "Think of the equation as a balanced scale. Whatever you do to one side, you "
            "must do to the other. Undo operations in reverse order: first undo addition "
            "or subtraction, then undo multiplication or division.\n\n"
            "The general form is $ax + b = c$. To isolate $x$, subtract $b$ from both "
            "sides and then divide both sides by $a$."
        ),
        "simple": (
            "An equation is like a see-saw that must stay level. If you take something "
            "off one side, you must take the same thing off the other side. Keep doing "
            "that until the letter is alone."
        ),
        "key_points": [
            "Perform the same operation on both sides of the equation.",
            "Undo addition/subtraction before multiplication/division.",
            "Check your answer by substituting it back into the original equation.",
            "The slope-intercept form $y = mx + b$ shows slope $m$ and y-intercept $b$.",
        ],
        "example": (
            "**Solve $3x + 5 = 20$.**\n\n"
            "1. Subtract 5 from both sides: $3x = 15$.\n"
            "2. Divide both sides by 3: $x = 5$.\n"
            "3. Check: $3(5) + 5 = 20$ ✓\n\n"
            "**Read a line:** for $y = -2x + 7$, the slope is $-2$ (the line falls as "
            "$x$ increases) and the y-intercept is $7$."
        ),
        "analogy": (
            "Solving an equation is like unwrapping a parcel. You remove the outer "
            "layer (the +5) before opening the inner box (the ×3) to reveal what is inside."
        ),
        "common_mistake": (
            "Changing only one side of the equation. If you subtract 5 from the left, "
            "you must subtract 5 from the right too."
        ),
        "resources": [
            {
                "title": "Khan Academy — Linear equations",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/math/algebra/one-variable-linear-equations",
            },
            {
                "title": "Math is Fun — Solving equations",
                "provider": "Math is Fun",
                "type": "Article",
                "url": "https://www.mathsisfun.com/algebra/equations-solving.html",
            },
        ],
    },
    "geometry-basics": {
        "slug": "geometry-basics",
        "subject": "mathematics",
        "title": "Geometry Basics",
        "level": "Beginner",
        "minutes": 18,
        "keywords": [
            "geometry",
            "triangle",
            "circle",
            "area",
            "perimeter",
            "angle",
            "pythagoras",
            "pythagorean theorem",
            "rectangle",
            "hypotenuse",
        ],
        "summary": "Measure shapes confidently using angles, area, perimeter and Pythagoras.",
        "overview": (
            "**Geometry** studies the size, shape and position of figures. Two ideas "
            "appear everywhere: **perimeter**, the distance around a shape, and **area**, "
            "the amount of surface it covers.\n\n"
            "Triangles are especially useful. The interior angles of any triangle add to "
            "$180°$. In a right triangle, the **Pythagorean theorem** connects the two "
            "shorter sides ($a$ and $b$) with the longest side, the hypotenuse ($c$): "
            "$a^2 + b^2 = c^2$.\n\n"
            "For circles, use the radius $r$: circumference $= 2\\pi r$ and area $= \\pi r^2$."
        ),
        "simple": (
            "Geometry is about measuring shapes. Perimeter is how far you walk around "
            "a shape; area is how much paint you need to cover it."
        ),
        "key_points": [
            "Angles in a triangle add up to $180°$.",
            "Complementary angles add to $90°$; supplementary angles add to $180°$.",
            "Pythagoras only applies to right triangles: $a^2 + b^2 = c^2$.",
            "Circle area is $\\pi r^2$; circumference is $2\\pi r$.",
        ],
        "example": (
            "**Find the hypotenuse** of a right triangle with legs $3$ cm and $4$ cm.\n\n"
            "$c^2 = 3^2 + 4^2 = 9 + 16 = 25$, so $c = 5$ cm.\n\n"
            "**Find the width** of a rectangle with perimeter $30$ and length $9$:\n\n"
            "$2(9 + w) = 30 \\Rightarrow 9 + w = 15 \\Rightarrow w = 6$."
        ),
        "analogy": (
            "The Pythagorean theorem is a shortcut for measuring a diagonal: if you walk "
            "3 blocks east and 4 blocks north, you are 5 blocks from where you started "
            "in a straight line."
        ),
        "common_mistake": (
            "Using the Pythagorean theorem on a triangle that is not a right triangle. "
            "Look for the $90°$ square symbol first."
        ),
        "resources": [
            {
                "title": "Khan Academy — Geometry",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/math/geometry",
            },
            {
                "title": "Math is Fun — Pythagoras' theorem",
                "provider": "Math is Fun",
                "type": "Article",
                "url": "https://www.mathsisfun.com/pythagoras.html",
            },
        ],
    },
    "probability-basics": {
        "slug": "probability-basics",
        "subject": "mathematics",
        "title": "Probability Basics",
        "level": "Beginner",
        "minutes": 15,
        "keywords": [
            "probability",
            "chance",
            "dice",
            "coin",
            "independent events",
            "random",
            "odds",
            "sample space",
        ],
        "summary": "Measure uncertainty with simple fractions and the rules of chance.",
        "overview": (
            "**Probability** measures how likely an event is. For equally likely outcomes:\n\n"
            "$$P(\\text{event}) = \\frac{\\text{number of favourable outcomes}}{\\text{total number of outcomes}}$$\n\n"
            "Probabilities range from $0$ (impossible) to $1$ (certain). For independent "
            "events, the probability that both happen is the product of their individual "
            "probabilities: $P(A \\text{ and } B) = P(A) \\times P(B)$.\n\n"
            "The complement rule is often the quickest route: "
            "$P(\\text{not } A) = 1 - P(A)$."
        ),
        "simple": (
            "Probability is a score from 0 to 1 that says how likely something is. "
            "A fair coin has a 1 in 2 chance of landing heads, written $\\frac{1}{2}$ "
            "or 50%."
        ),
        "key_points": [
            "A probability of 0 means impossible; 1 means certain.",
            "List the sample space to count outcomes accurately.",
            "For independent events, multiply their probabilities.",
            "The complement rule: $P(\\text{not } A) = 1 - P(A)$.",
        ],
        "example": (
            "A bag has 3 red and 2 blue marbles. Pick one at random.\n\n"
            "$P(\\text{red}) = \\frac{3}{5}$ and $P(\\text{blue}) = \\frac{2}{5}$. "
            "The two probabilities add to 1, as they must.\n\n"
            "Roll a fair die: $P(\\text{even}) = \\frac{3}{6} = \\frac{1}{2}$."
        ),
        "analogy": (
            "Probability is like a weather forecast: it does not tell you exactly what "
            "will happen, but it tells you how much to prepare for it."
        ),
        "common_mistake": (
            "Adding probabilities of independent events when you need both to happen. "
            "Use multiplication for 'and', addition for mutually exclusive 'or'."
        ),
        "resources": [
            {
                "title": "Khan Academy — Probability",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/math/statistics-probability/probability-library",
            },
            {
                "title": "Math is Fun — Probability",
                "provider": "Math is Fun",
                "type": "Article",
                "url": "https://www.mathsisfun.com/data/probability.html",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Physics
    # ------------------------------------------------------------------
    "newtons-laws": {
        "slug": "newtons-laws",
        "subject": "physics",
        "title": "Newton's Laws of Motion",
        "level": "Beginner",
        "minutes": 20,
        "keywords": [
            "newton",
            "force",
            "motion",
            "inertia",
            "acceleration",
            "mass",
            "f = ma",
            "action reaction",
        ],
        "summary": "Explain why objects stay still, speed up, slow down or change direction.",
        "overview": (
            "**Newton's three laws** connect force and motion.\n\n"
            "1. **First law (inertia):** an object stays at rest, or keeps moving at a "
            "constant velocity, unless a net external force acts on it.\n"
            "2. **Second law:** net force equals mass times acceleration, $F = ma$. "
            "A larger force produces more acceleration; a larger mass resists it.\n"
            "3. **Third law:** for every action there is an equal and opposite reaction, "
            "acting on a *different* object.\n\n"
            "Forces are measured in newtons (N). A net force of zero means velocity does "
            "not change, not that the object is necessarily stopped."
        ),
        "simple": (
            "Things do not start or stop moving by themselves. Push them with a force, "
            "and the heavier they are, the harder you must push to speed them up."
        ),
        "key_points": [
            "Net force, not any single force, determines acceleration.",
            "$F = ma$: force in N, mass in kg, acceleration in m/s².",
            "Inertia is an object's resistance to a change in motion.",
            "Action-reaction forces act on two different objects, so they do not cancel.",
        ],
        "example": (
            "A $10$ kg box is pushed with a net force of $20$ N.\n\n"
            "$a = \\frac{F}{m} = \\frac{20}{10} = 2\\ \\text{m/s}^2$.\n\n"
            "A $6$ kg object accelerating at $5\\ \\text{m/s}^2$ experiences "
            "$F = 6 \\times 5 = 30$ N."
        ),
        "analogy": (
            "Inertia is why a book stays on a table until you lift it, and why you lurch "
            "forward when a bus brakes — your body keeps moving while the bus slows down."
        ),
        "common_mistake": (
            "Assuming a moving object must have a force pushing it. At constant velocity, "
            "the net force is zero."
        ),
        "resources": [
            {
                "title": "Khan Academy — Forces and Newton's laws",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/physics/forces-newtons-laws",
            },
            {
                "title": "NASA — Newton's laws of motion",
                "provider": "NASA",
                "type": "Article",
                "url": "https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/",
            },
        ],
    },
    "ohm-law": {
        "slug": "ohm-law",
        "subject": "physics",
        "title": "Electricity & Ohm's Law",
        "level": "Beginner",
        "minutes": 18,
        "keywords": [
            "ohm",
            "voltage",
            "current",
            "resistance",
            "circuit",
            "series",
            "parallel",
            "electricity",
        ],
        "summary": "Connect voltage, current and resistance in simple circuits.",
        "overview": (
            "**Ohm's law** links three quantities in a circuit: voltage $V$ (volts), "
            "current $I$ (amperes) and resistance $R$ (ohms):\n\n"
            "$$V = IR$$\n\n"
            "Voltage is the electrical 'push', current is the flow of charge, and "
            "resistance opposes that flow. Rearrange the formula as $I = V/R$ or "
            "$R = V/I$ depending on what is unknown.\n\n"
            "In a **series** circuit, resistances add: $R_{\\text{total}} = R_1 + R_2$. "
            "The same current passes through each component. In a parallel circuit, the "
            "voltage across each branch is the same and the total resistance is smaller."
        ),
        "simple": (
            "Think of water in a pipe: voltage is the pump pressure, current is how much "
            "water flows, and resistance is a narrow section of pipe that slows it down."
        ),
        "key_points": [
            "$V = IR$; use consistent units: volts, amperes and ohms.",
            "Series resistances add together.",
            "Parallel branches share the same voltage.",
            "More resistance means less current for the same voltage.",
        ],
        "example": (
            "A $12$ V battery is connected across a $4\\ \\Omega$ resistor.\n\n"
            "$I = \\frac{V}{R} = \\frac{12}{4} = 3$ A.\n\n"
            "Two resistors of $2\\ \\Omega$ and $3\\ \\Omega$ in series have a total "
            "resistance of $5\\ \\Omega$."
        ),
        "analogy": (
            "A circuit is a water park slide. Voltage is the height giving the water "
            "energy, current is how much water moves, and resistance is the width of the "
            "slide slowing the flow."
        ),
        "common_mistake": (
            "Mixing units — for example using milliamperes in $V = IR$ without converting "
            "to amperes. Convert first, then calculate."
        ),
        "resources": [
            {
                "title": "Khan Academy — Electric circuits",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/physics/circuits-topic",
            },
            {
                "title": "PhET — Circuit construction kit",
                "provider": "University of Colorado",
                "type": "Simulation",
                "url": "https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc",
            },
        ],
    },
    "light-optics": {
        "slug": "light-optics",
        "subject": "physics",
        "title": "Light & Optics",
        "level": "Intermediate",
        "minutes": 18,
        "keywords": [
            "light",
            "optics",
            "reflection",
            "refraction",
            "lens",
            "mirror",
            "convex",
            "concave",
            "rainbow",
            "speed of light",
        ],
        "summary": "Follow light as it reflects, refracts and forms images.",
        "overview": (
            "**Light** is electromagnetic radiation that travels fastest in a vacuum "
            "(about $3 \\times 10^8$ m/s). When it meets a surface or a new material, "
            "three behaviours matter:\n\n"
            "- **Reflection:** light bounces off a surface. The angle of incidence equals "
            "the angle of reflection, both measured from the normal.\n"
            "- **Refraction:** light bends when it changes speed entering a new medium. "
            "It bends toward the normal when slowing down (e.g. air to glass).\n"
            "- **Dispersion:** different colours refract by different amounts, which is "
            "why a prism splits white light into a spectrum.\n\n"
            "**Convex lenses** converge light; **concave lenses** diverge it. A convex "
            "lens can form a real image on a screen when the object is beyond its focal point."
        ),
        "simple": (
            "Light travels in straight lines until something gets in the way. A mirror "
            "bounces it, water bends it, and a magnifying glass focuses it."
        ),
        "key_points": [
            "Angle of incidence equals angle of reflection.",
            "Refraction happens because light changes speed in a new medium.",
            "Convex lenses converge light; concave lenses diverge it.",
            "White light contains a spectrum of colours.",
        ],
        "example": (
            "A ray hits a mirror at $35°$ from the normal. It reflects at $35°$ on the "
            "other side of the normal.\n\n"
            "A straw looks bent at the water surface because light from the straw bends "
            "as it leaves water and enters air before reaching your eyes."
        ),
        "analogy": (
            "Refraction is like a shopping trolley moving from a smooth floor onto a "
            "carpet at an angle: one wheel slows first, so the trolley turns."
        ),
        "common_mistake": (
            "Measuring angles from the mirror surface instead of from the normal (the "
            "perpendicular line). Always measure from the normal."
        ),
        "resources": [
            {
                "title": "Khan Academy — Light and waves",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/physics/light-waves",
            },
            {
                "title": "PhET — Bending light",
                "provider": "University of Colorado",
                "type": "Simulation",
                "url": "https://phet.colorado.edu/en/simulations/bending-light",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Chemistry
    # ------------------------------------------------------------------
    "atomic-structure": {
        "slug": "atomic-structure",
        "subject": "chemistry",
        "title": "Atomic Structure",
        "level": "Beginner",
        "minutes": 16,
        "keywords": [
            "atom",
            "proton",
            "neutron",
            "electron",
            "atomic number",
            "mass number",
            "isotope",
            "nucleus",
            "chemistry",
        ],
        "summary": "Understand protons, neutrons and electrons — the building blocks of atoms.",
        "overview": (
            "An **atom** has a tiny, dense nucleus containing **protons** (positive) and "
            "**neutrons** (neutral), surrounded by **electrons** (negative) in energy levels.\n\n"
            "The **atomic number** is the number of protons. It identifies the element. "
            "In a neutral atom, the number of electrons equals the number of protons. The "
            "**mass number** is protons plus neutrons.\n\n"
            "**Isotopes** are atoms of the same element with different numbers of "
            "neutrons. They have the same atomic number but different mass numbers."
        ),
        "simple": (
            "An atom is like a tiny solar system: a centre (nucleus) holding protons and "
            "neutrons, with electrons moving around the outside. The number of protons "
            "tells you which element it is."
        ),
        "key_points": [
            "Protons are positive, electrons negative, neutrons neutral.",
            "Atomic number = number of protons.",
            "Mass number = protons + neutrons.",
            "Isotopes differ only in their number of neutrons.",
        ],
        "example": (
            "Carbon-12 has atomic number 6 and mass number 12.\n\n"
            "- Protons: 6\n- Electrons (neutral atom): 6\n- Neutrons: $12 - 6 = 6$.\n\n"
            "Carbon-14 is an isotope with 8 neutrons instead of 6."
        ),
        "analogy": (
            "The nucleus is a crowded town centre and the electrons are commuters moving "
            "in distant orbits around it. Most of the atom is empty space."
        ),
        "common_mistake": (
            "Confusing atomic number with mass number. Atomic number counts protons only; "
            "mass number counts protons plus neutrons."
        ),
        "resources": [
            {
                "title": "Khan Academy — Atomic structure",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/chemistry/atomic-structure-and-properties",
            },
            {
                "title": "BBC Bitesize — Atomic structure",
                "provider": "BBC Bitesize",
                "type": "Article",
                "url": "https://www.bbc.co.uk/bitesize/topics/z3yf4j6",
            },
        ],
    },
    "acids-bases": {
        "slug": "acids-bases",
        "subject": "chemistry",
        "title": "Acids, Bases & pH",
        "level": "Beginner",
        "minutes": 15,
        "keywords": [
            "acid",
            "base",
            "alkali",
            "ph",
            "neutralisation",
            "neutralization",
            "litmus",
            "indicator",
            "hydrochloric",
        ],
        "summary": "Use pH and indicators to identify acids and bases, and neutralise them.",
        "overview": (
            "**Acids** release hydrogen ions ($H^+$) in water; **bases** accept them. "
            "A soluble base is called an **alkali**. The **pH scale** runs from 0 to 14:\n\n"
            "- pH below 7: acidic (e.g. lemon juice, stomach acid)\n"
            "- pH equal to 7: neutral (pure water)\n"
            "- pH above 7: basic/alkaline (e.g. soap, baking soda)\n\n"
            "When an acid and a base react in the right proportions, they "
            "**neutralise** each other to form a salt and water:\n\n"
            "acid + base → salt + water."
        ),
        "simple": (
            "Acids taste sour (like lemons) and bases feel slippery (like soap). The pH "
            "scale is a score: below 7 is acidic, 7 is neutral, above 7 is basic."
        ),
        "key_points": [
            "pH < 7 is acidic; pH = 7 is neutral; pH > 7 is basic.",
            "Red litmus turns blue in a base; blue litmus turns red in an acid.",
            "Neutralisation produces a salt and water.",
            "Strong acids and bases should always be handled carefully.",
        ],
        "example": (
            "Hydrochloric acid reacts with sodium hydroxide:\n\n"
            "$HCl + NaOH \\rightarrow NaCl + H_2O$\n\n"
            "The products are table salt and water. A pH probe placed in the mixture "
            "would move toward 7 as neutralisation completes."
        ),
        "analogy": (
            "Acids and bases are opposite teams. Mix just enough of each and the game is "
            "balanced — that balance point is neutral, pH 7."
        ),
        "common_mistake": (
            "Thinking a stronger acid always has a lower concentration. Strength is about "
            "how completely an acid ionises; concentration is about how much is dissolved."
        ),
        "resources": [
            {
                "title": "Khan Academy — Acids and bases",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/chemistry/acids-and-bases",
            },
            {
                "title": "PhET — pH scale",
                "provider": "University of Colorado",
                "type": "Simulation",
                "url": "https://phet.colorado.edu/en/simulations/ph-scale",
            },
        ],
    },
    "chemical-reactions": {
        "slug": "chemical-reactions",
        "subject": "chemistry",
        "title": "Chemical Reactions",
        "level": "Beginner",
        "minutes": 17,
        "keywords": [
            "chemical reaction",
            "reactant",
            "product",
            "equation",
            "conservation of mass",
            "catalyst",
            "exothermic",
            "endothermic",
            "combustion",
        ],
        "summary": "Read reaction equations, balance atoms and spot energy changes.",
        "overview": (
            "A **chemical reaction** rearranges atoms to form new substances. Starting "
            "materials are **reactants**; new substances are **products**. We write:\n\n"
            "reactants → products\n\n"
            "The **law of conservation of mass** says atoms are neither created nor "
            "destroyed, so every element must be balanced on both sides. Coefficients "
            "show how many particles participate.\n\n"
            "Reactions can release energy (**exothermic**) or absorb it (**endothermic**). "
            "A **catalyst** speeds up a reaction without being used up."
        ),
        "simple": (
            "A chemical reaction is a rearrangement: atoms check out of their old groups "
            "and check into new ones. No atoms disappear, so both sides of the equation "
            "must contain the same atoms."
        ),
        "key_points": [
            "Reactants are on the left, products on the right.",
            "Balance atoms, not just molecules, when writing equations.",
            "Catalysts speed up reactions but are not consumed.",
            "Exothermic releases heat; endothermic absorbs heat.",
        ],
        "example": (
            "Methane burns in oxygen:\n\n"
            "$CH_4 + 2O_2 \\rightarrow CO_2 + 2H_2O$\n\n"
            "Check: 1 C, 4 H and 4 O on each side. The reaction releases heat, so it is "
            "exothermic."
        ),
        "analogy": (
            "Atoms are like Lego bricks. A reaction takes apart one model and builds a "
            "different one — the same bricks are still there, just rearranged."
        ),
        "common_mistake": (
            "Balancing by changing subscripts (e.g. writing $H_2O$ as $H_2O_2$). Change "
            "coefficients in front of formulas, never the formulas themselves."
        ),
        "resources": [
            {
                "title": "Khan Academy — Chemical reactions",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/chemistry/chemical-reactions-stoichiometry",
            },
            {
                "title": "BBC Bitesize — Chemical reactions",
                "provider": "BBC Bitesize",
                "type": "Article",
                "url": "https://www.bbc.co.uk/bitesize/topics/zs2pdmn",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Biology
    # ------------------------------------------------------------------
    "cell-structure": {
        "slug": "cell-structure",
        "subject": "biology",
        "title": "Cell Structure",
        "level": "Beginner",
        "minutes": 15,
        "keywords": [
            "cell",
            "nucleus",
            "mitochondria",
            "membrane",
            "cytoplasm",
            "cell wall",
            "chloroplast",
            "organelle",
            "biology",
        ],
        "summary": "Tour the parts of a cell and what each organelle does.",
        "overview": (
            "Cells are the basic unit of life. A **cell membrane** surrounds the cell and "
            "controls what enters and leaves. Inside, the **cytoplasm** is a jelly-like "
            "fluid where many reactions happen, and the **nucleus** contains DNA and "
            "directs activities.\n\n"
            "**Mitochondria** release energy from food through respiration — the cell's "
            "powerhouses. **Ribosomes** build proteins.\n\n"
            "Plant cells also have a rigid **cell wall** made of cellulose and "
            "**chloroplasts** for photosynthesis. Animal cells do not have these two "
            "structures."
        ),
        "simple": (
            "A cell is like a tiny factory. The nucleus is the manager, mitochondria are "
            "the power station, the membrane is the security gate, and ribosomes are the "
            "workers building proteins."
        ),
        "key_points": [
            "The cell membrane is selectively permeable.",
            "The nucleus stores genetic material and controls the cell.",
            "Mitochondria carry out aerobic respiration to release energy.",
            "Plant cells have a cell wall and chloroplasts; animal cells do not.",
        ],
        "example": (
            "A leaf cell needs energy and also makes food. Its mitochondria respire sugar "
            "for energy, while its chloroplasts use sunlight to make glucose. A root hair "
            "cell in the same plant has no chloroplasts because it is underground and "
            "receives no light."
        ),
        "analogy": (
            "A cell is a city: the nucleus is city hall, mitochondria are power plants, "
            "the membrane is the border checkpoint, and ribosomes are factories."
        ),
        "common_mistake": (
            "Saying all plant cells have chloroplasts. Root cells, for example, usually "
            "do not because they are not exposed to light."
        ),
        "resources": [
            {
                "title": "Khan Academy — Cell structure",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/biology/structure-of-a-cell",
            },
            {
                "title": "Your Genome — Cell basics",
                "provider": "Wellcome Genome Campus",
                "type": "Article",
                "url": "https://www.yourgenome.org/theme/what-is-a-cell/",
            },
        ],
    },
    "photosynthesis": {
        "slug": "photosynthesis",
        "subject": "biology",
        "title": "Photosynthesis",
        "level": "Beginner",
        "minutes": 16,
        "keywords": [
            "photosynthesis",
            "chlorophyll",
            "chloroplast",
            "sunlight",
            "glucose",
            "oxygen",
            "carbon dioxide",
            "plant",
            "leaf",
        ],
        "summary": "See how plants turn sunlight, water and carbon dioxide into food.",
        "overview": (
            "**Photosynthesis** is how plants, algae and some bacteria make their own "
            "food. In plant cells, it happens in **chloroplasts**, which contain the green "
            "pigment **chlorophyll**.\n\n"
            "The overall word equation is:\n\n"
            "carbon dioxide + water + light energy → glucose + oxygen\n\n"
            "Chlorophyll absorbs mainly red and blue light and reflects green light, "
            "which is why leaves look green. The oxygen released comes from splitting "
            "water molecules, not from carbon dioxide."
        ),
        "simple": (
            "Plants are solar-powered kitchens. They take in water and carbon dioxide, "
            "use sunlight as the energy source, and cook up sugar while releasing oxygen "
            "for us to breathe."
        ),
        "key_points": [
            "Inputs: carbon dioxide, water and light energy.",
            "Outputs: glucose (chemical energy) and oxygen.",
            "Chlorophyll absorbs light; chloroplasts are the site of photosynthesis.",
            "The oxygen released comes from water.",
        ],
        "example": (
            "A leaf in sunlight takes in $CO_2$ through tiny pores called stomata and "
            "draws water up from the roots. Chloroplasts use light to make glucose, "
            "which the plant stores as starch or uses for growth. Oxygen diffuses out "
            "through the stomata."
        ),
        "analogy": (
            "Photosynthesis is like charging a battery with solar panels. Sunlight charges "
            "the plant's 'battery' in the form of glucose, and oxygen is the clean "
            "by-product."
        ),
        "common_mistake": (
            "Saying plants only photosynthesise and never respire. Plants respire all the "
            "time; photosynthesis happens only when light is available."
        ),
        "resources": [
            {
                "title": "Khan Academy — Photosynthesis",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/biology/photosynthesis-in-plants",
            },
            {
                "title": "BBC Bitesize — Photosynthesis",
                "provider": "BBC Bitesize",
                "type": "Article",
                "url": "https://www.bbc.co.uk/bitesize/topics/zxfrwmn",
            },
        ],
    },
    "digestion": {
        "slug": "digestion",
        "subject": "biology",
        "title": "Human Digestion",
        "level": "Beginner",
        "minutes": 17,
        "keywords": [
            "digestion",
            "digestive system",
            "stomach",
            "small intestine",
            "liver",
            "enzyme",
            "amylase",
            "bile",
            "absorption",
        ],
        "summary": "Follow food through the body and see where nutrients are absorbed.",
        "overview": (
            "**Digestion** breaks large food molecules into small, absorbable nutrients. "
            "It starts in the **mouth**, where teeth grind food and salivary **amylase** "
            "begins breaking down starch.\n\n"
            "Food travels down the oesophagus to the **stomach**, which churns it with "
            "acid and enzymes. In the **small intestine**, enzymes from the pancreas and "
            "bile from the liver break down fats, proteins and carbohydrates. Most "
            "nutrients are absorbed here through finger-like villi that increase surface "
            "area.\n\n"
            "The **large intestine** absorbs water and salts, forming solid waste."
        ),
        "simple": (
            "Digestion is a journey: food is chopped in the mouth, churned in the stomach, "
            "broken into tiny pieces in the small intestine, and the useful parts are "
            "absorbed into the blood."
        ),
        "key_points": [
            "Digestion begins in the mouth with chewing and amylase.",
            "The stomach uses acid and enzymes to break food down.",
            "The small intestine is the main site of nutrient absorption.",
            "Bile is made by the liver and stored in the gallbladder.",
        ],
        "example": (
            "Bread contains starch. Salivary amylase starts converting it to simpler "
            "sugars. Further enzymes in the small intestine complete the breakdown, and "
            "the sugars are absorbed into the bloodstream through villi."
        ),
        "analogy": (
            "The digestive system is an assembly line that disassembles a meal: each "
            "station breaks it into smaller parts, and the small intestine is the "
            "packing department that sends nutrients into the body."
        ),
        "common_mistake": (
            "Thinking the stomach absorbs most nutrients. It mainly digests food; the "
            "small intestine does most of the absorption."
        ),
        "resources": [
            {
                "title": "Khan Academy — Human digestive system",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/science/biology/human-biology",
            },
            {
                "title": "BBC Bitesize — The digestive system",
                "provider": "BBC Bitesize",
                "type": "Article",
                "url": "https://www.bbc.co.uk/bitesize/topics/zf339j6",
            },
        ],
    },
    # ------------------------------------------------------------------
    # Computer Science
    # ------------------------------------------------------------------
    "python-basics": {
        "slug": "python-basics",
        "subject": "computer-science",
        "title": "Python Fundamentals",
        "level": "Beginner",
        "minutes": 20,
        "keywords": [
            "python",
            "programming",
            "variable",
            "loop",
            "list",
            "print",
            "function",
            "range",
            "code",
            "syntax",
        ],
        "summary": "Write your first Python programs with variables, lists and loops.",
        "overview": (
            "Python is a readable, general-purpose language. A **variable** stores a "
            "value; a **list** stores an ordered collection; a **loop** repeats work.\n\n"
            "```python\n"
            "student = \"Aarav\"\n"
            "scores = [78, 85, 91]\n"
            "for score in scores:\n"
            "    print(score)\n"
            "```\n\n"
            "Operator precedence matters: multiplication happens before addition, so "
            "`3 + 2 * 4` is `11`. `range(3)` produces `0, 1, 2` — the stop value is "
            "excluded. Use descriptive variable names, and indent code blocks "
            "consistently (four spaces is the convention)."
        ),
        "simple": (
            "Python is a set of instructions written in near-English. You save values in "
            "variables, group them in lists, and use loops to repeat actions without "
            "copying code."
        ),
        "key_points": [
            "Variables store values; names are case-sensitive.",
            "Lists are ordered and indexed from 0.",
            "`range(n)` starts at 0 and stops before n.",
            "Indentation defines code blocks in Python.",
        ],
        "example": (
            "```python\n"
            "name = \"Riya\"\n"
            "marks = [72, 88, 95]\n"
            "total = sum(marks)\n"
            "average = total / len(marks)\n"
            "print(f\"{name}: {average:.1f}%\")\n"
            "# Riya: 85.0%\n"
            "```"
        ),
        "analogy": (
            "A variable is a labelled box, a list is a shelf of boxes, and a loop is a "
            "worker who visits each box on the shelf and does the same task."
        ),
        "common_mistake": (
            "Using reserved words such as `class` or `for` as variable names, or starting "
            "a name with a digit. Use `student_age`, not `2age`."
        ),
        "resources": [
            {
                "title": "The Python Tutorial",
                "provider": "Python Software Foundation",
                "type": "Documentation",
                "url": "https://docs.python.org/3/tutorial/",
            },
            {
                "title": "W3Schools — Python lists",
                "provider": "W3Schools",
                "type": "Practice",
                "url": "https://www.w3schools.com/python/python_lists.asp",
            },
        ],
    },
    "data-structures": {
        "slug": "data-structures",
        "subject": "computer-science",
        "title": "Data Structures",
        "level": "Intermediate",
        "minutes": 20,
        "keywords": [
            "data structure",
            "stack",
            "queue",
            "list",
            "array",
            "dictionary",
            "set",
            "fifo",
            "lifo",
            "algorithm",
        ],
        "summary": "Choose the right container for storing and finding data efficiently.",
        "overview": (
            "A **data structure** organizes data so programs can use it efficiently. "
            "Common choices:\n\n"
            "- **List/array:** ordered items accessed by index. Index lookup is fast "
            "($O(1)$).\n"
            "- **Stack:** last in, first out (LIFO) — like a pile of plates.\n"
            "- **Queue:** first in, first out (FIFO) — like a ticket line.\n"
            "- **Dictionary/map:** key-value pairs for fast lookup by key.\n"
            "- **Set:** stores unique values and supports fast membership tests.\n\n"
            "The best structure depends on the operations you need most often."
        ),
        "simple": (
            "Data structures are containers with different rules. A stack is a pile of "
            "plates; a queue is a line at a counter; a dictionary is like a contact list "
            "where each name points to a number."
        ),
        "key_points": [
            "Stacks follow LIFO; queues follow FIFO.",
            "Lists/arrays support fast access by index.",
            "Dictionaries map unique keys to values.",
            "Sets automatically remove duplicates.",
        ],
        "example": (
            "Undo in a text editor uses a **stack**: the most recent action is undone "
            "first. A printer queue uses a **queue**: jobs print in the order they arrive. "
            "A phone contact list is a **dictionary**: a name maps to a number."
        ),
        "analogy": (
            "Choosing a data structure is like choosing a kitchen container: a bottle for "
            "liquids, a tray for eggs, a labelled jar for spices. The right container "
            "makes the job easier."
        ),
        "common_mistake": (
            "Using a list and searching through it repeatedly when a dictionary or set "
            "would give much faster lookups."
        ),
        "resources": [
            {
                "title": "GeeksforGeeks — Data structures",
                "provider": "GeeksforGeeks",
                "type": "Article",
                "url": "https://www.geeksforgeeks.org/data-structures/",
            },
            {
                "title": "Python — Data structures tutorial",
                "provider": "Python Software Foundation",
                "type": "Documentation",
                "url": "https://docs.python.org/3/tutorial/datastructures.html",
            },
        ],
    },
    "sql-basics": {
        "slug": "sql-basics",
        "subject": "computer-science",
        "title": "Databases & SQL",
        "level": "Beginner",
        "minutes": 18,
        "keywords": [
            "sql",
            "database",
            "select",
            "where",
            "table",
            "primary key",
            "join",
            "query",
            "row",
            "column",
        ],
        "summary": "Query tables with SELECT, filter with WHERE and combine data with JOIN.",
        "overview": (
            "A **relational database** stores data in tables made of rows (records) and "
            "columns (fields). **SQL** (Structured Query Language) is used to create and "
            "query those tables.\n\n"
            "Core statements:\n\n"
            "```sql\n"
            "SELECT name, score FROM students WHERE score >= 80;\n"
            "```\n\n"
            "- `SELECT` chooses columns.\n"
            "- `WHERE` filters rows.\n"
            "- `ORDER BY` sorts results.\n"
            "- `JOIN` combines rows from related tables using a shared key.\n\n"
            "A **primary key** uniquely identifies each row. `COUNT(*)` returns the number "
            "of matching rows."
        ),
        "simple": (
            "A database is a set of spreadsheets. SQL is the set of instructions you use "
            "to ask questions like 'show me all students who scored above 80'."
        ),
        "key_points": [
            "`SELECT` retrieves data; `WHERE` filters it.",
            "Primary keys are unique for each row.",
            "`JOIN` connects tables through related keys.",
            "`COUNT(*)` counts rows; `ORDER BY` sorts them.",
        ],
        "example": (
            "```sql\n"
            "SELECT students.name, marks.score\n"
            "FROM students\n"
            "JOIN marks ON students.id = marks.student_id\n"
            "WHERE marks.score >= 80\n"
            "ORDER BY marks.score DESC;\n"
            "```\n\n"
            "This lists high-scoring students from highest to lowest."
        ),
        "analogy": (
            "A database is a library. Tables are shelves, rows are books, columns are "
            "details about each book, and SQL is the librarian who fetches exactly what "
            "you ask for."
        ),
        "common_mistake": (
            "Using `SELECT *` everywhere. Fetch only the columns you need, especially in "
            "large tables, to keep queries efficient."
        ),
        "resources": [
            {
                "title": "SQLBolt — Learn SQL interactively",
                "provider": "SQLBolt",
                "type": "Practice",
                "url": "https://sqlbolt.com/",
            },
            {
                "title": "W3Schools — SQL tutorial",
                "provider": "W3Schools",
                "type": "Course",
                "url": "https://www.w3schools.com/sql/",
            },
        ],
    },
    # ------------------------------------------------------------------
    # English
    # ------------------------------------------------------------------
    "tenses": {
        "slug": "tenses",
        "subject": "english",
        "title": "Grammar & Tenses",
        "level": "Beginner",
        "minutes": 15,
        "keywords": [
            "tense",
            "grammar",
            "past",
            "present",
            "future",
            "present perfect",
            "past continuous",
            "verb",
            "sentence",
        ],
        "summary": "Use verb tenses to show exactly when an action happens.",
        "overview": (
            "**Tense** tells us when an action happens. The three main time frames are "
            "past, present and future, and each has simple, continuous and perfect forms.\n\n"
            "- **Simple present:** habits and facts — *She walks to school.*\n"
            "- **Present continuous:** happening now — *She is walking to school.*\n"
            "- **Simple past:** finished action — *She walked to school yesterday.*\n"
            "- **Present perfect:** past action with a present connection — *She has "
            "walked to school since 2020.*\n"
            "- **Past continuous:** ongoing action in the past — *She was walking when "
            "it began to rain.*\n\n"
            "Match the tense to the time clue in the sentence (yesterday, now, since, "
            "tomorrow)."
        ),
        "simple": (
            "Tenses are time labels for verbs. 'I eat' is a habit, 'I am eating' is "
            "happening now, 'I ate' is finished, and 'I will eat' has not happened yet."
        ),
        "key_points": [
            "Simple present is for habits and general truths.",
            "Simple past is for completed actions at a known past time.",
            "Present perfect links the past to now, often with *since* or *for*.",
            "Past continuous describes an action in progress in the past.",
        ],
        "example": (
            "- *She **goes** to school every day.* (habit → simple present)\n"
            "- *I **finished** my homework yesterday.* (completed → simple past)\n"
            "- *They **have lived** here since 2020.* (started in past, still true → "
            "present perfect)\n"
            "- *He **was reading** when the phone rang.* (ongoing past action)"
        ),
        "analogy": (
            "Tenses are like timestamps on photos: each verb tells you whether the picture "
            "was taken yesterday, is happening now, or is planned for tomorrow."
        ),
        "common_mistake": (
            "Using present perfect with a finished past time: say *I saw him yesterday*, "
            "not *I have seen him yesterday*."
        ),
        "resources": [
            {
                "title": "British Council — English grammar",
                "provider": "British Council",
                "type": "Course",
                "url": "https://learnenglish.britishcouncil.org/grammar",
            },
            {
                "title": "Purdue OWL — Verb tenses",
                "provider": "Purdue University",
                "type": "Article",
                "url": "https://owl.purdue.edu/owl/general_writing/grammar/verb_tenses/index.html",
            },
        ],
    },
    "comprehension": {
        "slug": "comprehension",
        "subject": "english",
        "title": "Reading Comprehension",
        "level": "Intermediate",
        "minutes": 18,
        "keywords": [
            "reading",
            "comprehension",
            "passage",
            "main idea",
            "inference",
            "context clues",
            "author purpose",
            "vocabulary",
        ],
        "summary": "Read actively to find main ideas, evidence and implied meaning.",
        "overview": (
            "**Reading comprehension** is the ability to understand, interpret and "
            "evaluate a text. Strong readers do three things:\n\n"
            "1. **Skim** for the main idea — what is the passage mostly about?\n"
            "2. **Scan** for evidence — which sentence supports the answer?\n"
            "3. **Infer** — combine clues with background knowledge to read between the "
            "lines.\n\n"
            "For vocabulary questions, use **context clues** from nearby words. For "
            "author's purpose questions, ask whether the writer is informing, persuading, "
            "explaining or entertaining. Always return to the text rather than relying on "
            "memory."
        ),
        "simple": (
            "Comprehension means really understanding what you read. Ask yourself: What "
            "is this mostly about? Which sentence proves my answer? What does the writer "
            "want me to think or feel?"
        ),
        "key_points": [
            "The main idea is the central point, not a small detail.",
            "Answers should be supported by evidence from the passage.",
            "Inference uses clues plus reasoning.",
            "Context clues help you work out unfamiliar words.",
        ],
        "example": (
            "Passage: *Riya missed the bus, so she walked to school and arrived late.*\n\n"
            "Question: Why did Riya arrive late?\n\n"
            "Answer: She missed the bus and had to walk. The word *so* signals cause and "
            "effect, and the evidence is stated directly in the sentence."
        ),
        "analogy": (
            "Reading a passage is like investigating a case: the main idea is the case "
            "summary, and each answer must be backed by evidence from the scene."
        ),
        "common_mistake": (
            "Choosing an answer that sounds true in general but is not supported by the "
            "passage. Always check the text."
        ),
        "resources": [
            {
                "title": "Khan Academy — Reading and writing",
                "provider": "Khan Academy",
                "type": "Course",
                "url": "https://www.khanacademy.org/test-prep/sat-reading-and-writing",
            },
            {
                "title": "ReadWriteThink — Comprehension strategies",
                "provider": "NCTE",
                "type": "Article",
                "url": "https://www.readwritethink.org/classroom-resources/strategy-guides",
            },
        ],
    },
    "essay-writing": {
        "slug": "essay-writing",
        "subject": "english",
        "title": "Essay Writing",
        "level": "Intermediate",
        "minutes": 20,
        "keywords": [
            "essay",
            "writing",
            "thesis",
            "introduction",
            "conclusion",
            "paragraph",
            "topic sentence",
            "transition",
            "argument",
        ],
        "summary": "Plan, structure and polish a clear five-paragraph essay.",
        "overview": (
            "A strong essay has a clear **thesis** — the main claim you are making — and "
            "a structure that supports it.\n\n"
            "A common structure is the five-paragraph essay:\n\n"
            "1. **Introduction:** hook, context and thesis statement.\n"
            "2. **Body paragraph 1:** topic sentence, evidence, explanation.\n"
            "3. **Body paragraph 2:** another reason with evidence.\n"
            "4. **Body paragraph 3:** a third reason or a counterargument and response.\n"
            "5. **Conclusion:** restate the thesis, summarise key points and end with a "
            "memorable final thought. Do not introduce new evidence.\n\n"
            "Use **transitions** (*however, therefore, in addition*) to guide the reader."
        ),
        "simple": (
            "An essay is an argument in writing. Tell the reader your main point in the "
            "introduction, explain each reason in its own paragraph, and remind them of "
            "your point at the end."
        ),
        "key_points": [
            "The thesis states the main argument, usually at the end of the introduction.",
            "Each body paragraph starts with a topic sentence.",
            "Evidence must be explained, not just quoted.",
            "The conclusion restates the thesis without adding new evidence.",
        ],
        "example": (
            "Weak: *Social media is bad.*\n\n"
            "Stronger thesis: *Although social media helps students stay connected, its "
            "effect on concentration makes it a harmful study tool unless used with clear "
            "limits.*\n\n"
            "The stronger thesis is specific, acknowledges a counterpoint and sets up the "
            "body paragraphs."
        ),
        "analogy": (
            "An essay is a journey. The introduction tells the reader where you are going, "
            "each body paragraph is a step along the route, and the conclusion reminds "
            "them of the destination."
        ),
        "common_mistake": (
            "Starting body paragraphs with evidence instead of a topic sentence, so the "
            "reader cannot see what the paragraph is proving."
        ),
        "resources": [
            {
                "title": "Purdue OWL — Essay writing",
                "provider": "Purdue University",
                "type": "Article",
                "url": "https://owl.purdue.edu/owl/general_writing/academic_writing/essay_writing/index.html",
            },
            {
                "title": "Harvard — Writing center resources",
                "provider": "Harvard University",
                "type": "Guide",
                "url": "https://writingcenter.fas.harvard.edu/resources",
            },
        ],
    },
}

# ---------------------------------------------------------------------------
# Quiz bank: five questions per topic, mixed difficulty.
# ---------------------------------------------------------------------------
_QUESTION_ROWS: list[dict[str, Any]] = [
    # Linear equations
    {
        "topic": "linear-equations",
        "question": "Solve for x: 3x + 5 = 20.",
        "options": ["3", "5", "15", "25"],
        "answer": 1,
        "explanation": "Subtract 5 from both sides to get 3x = 15, then divide by 3: x = 5.",
        "difficulty": "easy",
    },
    {
        "topic": "linear-equations",
        "question": "If 2(x − 3) = 10, what is x?",
        "options": ["2", "5", "8", "13"],
        "answer": 2,
        "explanation": "Divide both sides by 2: x − 3 = 5. Add 3: x = 8.",
        "difficulty": "easy",
    },
    {
        "topic": "linear-equations",
        "question": "What is the slope of the line y = −2x + 7?",
        "options": ["−2", "2", "7", "1/2"],
        "answer": 0,
        "explanation": "In slope-intercept form y = mx + b, the coefficient of x is the slope: −2.",
        "difficulty": "medium",
    },
    {
        "topic": "linear-equations",
        "question": "Which ordered pair satisfies 4x − 2y = 8?",
        "options": ["(1, 1)", "(2, 3)", "(3, 2)", "(0, 4)"],
        "answer": 2,
        "explanation": "Substitute (3, 2): 4(3) − 2(2) = 12 − 4 = 8. The other pairs do not satisfy the equation.",
        "difficulty": "medium",
    },
    {
        "topic": "linear-equations",
        "question": "Solve for x: x/4 + 7 = 10.",
        "options": ["3", "12", "28", "40"],
        "answer": 1,
        "explanation": "Subtract 7: x/4 = 3. Multiply both sides by 4: x = 12.",
        "difficulty": "hard",
    },
    # Geometry
    {
        "topic": "geometry-basics",
        "question": "What is the sum of the interior angles of any triangle?",
        "options": ["90°", "180°", "270°", "360°"],
        "answer": 1,
        "explanation": "The three interior angles of a triangle always add up to 180°.",
        "difficulty": "easy",
    },
    {
        "topic": "geometry-basics",
        "question": "A right triangle has legs of 3 cm and 4 cm. How long is the hypotenuse?",
        "options": ["5 cm", "6 cm", "7 cm", "25 cm"],
        "answer": 0,
        "explanation": "Using Pythagoras: c² = 3² + 4² = 9 + 16 = 25, so c = 5 cm.",
        "difficulty": "easy",
    },
    {
        "topic": "geometry-basics",
        "question": "What is the area of a circle with radius 5?",
        "options": ["5π", "10π", "25π", "50π"],
        "answer": 2,
        "explanation": "Area = πr² = π × 5² = 25π.",
        "difficulty": "medium",
    },
    {
        "topic": "geometry-basics",
        "question": "Two angles are complementary. One measures 35°. What is the other?",
        "options": ["45°", "55°", "65°", "145°"],
        "answer": 1,
        "explanation": "Complementary angles add to 90°, so the other angle is 90° − 35° = 55°.",
        "difficulty": "easy",
    },
    {
        "topic": "geometry-basics",
        "question": "A rectangle has perimeter 30 and length 9. What is its width?",
        "options": ["3", "6", "12", "21"],
        "answer": 1,
        "explanation": "2(9 + w) = 30, so 9 + w = 15 and w = 6.",
        "difficulty": "medium",
    },
    # Probability
    {
        "topic": "probability-basics",
        "question": "What is the probability of getting heads on a fair coin toss?",
        "options": ["0", "1/4", "1/2", "1"],
        "answer": 2,
        "explanation": "There are two equally likely outcomes (heads, tails) and one favourable outcome, so P = 1/2.",
        "difficulty": "easy",
    },
    {
        "topic": "probability-basics",
        "question": "A bag has 3 red and 2 blue marbles. What is P(red)?",
        "options": ["2/5", "3/5", "1/2", "3/2"],
        "answer": 1,
        "explanation": "There are 3 red marbles out of 5 total, so P(red) = 3/5.",
        "difficulty": "easy",
    },
    {
        "topic": "probability-basics",
        "question": "What is the probability of rolling an even number on a fair six-sided die?",
        "options": ["1/6", "1/3", "1/2", "2/3"],
        "answer": 2,
        "explanation": "The even outcomes are 2, 4 and 6 — three out of six, which simplifies to 1/2.",
        "difficulty": "easy",
    },
    {
        "topic": "probability-basics",
        "question": "What is the probability of an impossible event?",
        "options": ["0", "0.5", "1", "It depends on the event"],
        "answer": 0,
        "explanation": "An impossible event has no favourable outcomes, so its probability is 0.",
        "difficulty": "easy",
    },
    {
        "topic": "probability-basics",
        "question": "A and B are independent with P(A) = 0.4 and P(B) = 0.5. What is P(A and B)?",
        "options": ["0.1", "0.2", "0.45", "0.9"],
        "answer": 1,
        "explanation": "For independent events, multiply: P(A and B) = 0.4 × 0.5 = 0.2.",
        "difficulty": "medium",
    },
    # Newton's laws
    {
        "topic": "newtons-laws",
        "question": "Newton's first law is also known as the law of…",
        "options": ["Acceleration", "Inertia", "Action-reaction", "Gravitation"],
        "answer": 1,
        "explanation": "The first law describes inertia: an object keeps its state of motion unless a net force acts on it.",
        "difficulty": "easy",
    },
    {
        "topic": "newtons-laws",
        "question": "A 10 kg box experiences a net force of 20 N. What is its acceleration?",
        "options": ["0.5 m/s²", "2 m/s²", "10 m/s²", "200 m/s²"],
        "answer": 1,
        "explanation": "a = F/m = 20/10 = 2 m/s².",
        "difficulty": "medium",
    },
    {
        "topic": "newtons-laws",
        "question": "Which statement best describes Newton's third law?",
        "options": [
            "An object at rest stays at rest.",
            "Force equals mass times acceleration.",
            "Every action has an equal and opposite reaction.",
            "Objects fall at the same rate in a vacuum.",
        ],
        "answer": 2,
        "explanation": "The third law says forces come in equal and opposite pairs acting on different objects.",
        "difficulty": "easy",
    },
    {
        "topic": "newtons-laws",
        "question": "What is the SI unit of force?",
        "options": ["Joule", "Newton", "Watt", "Pascal"],
        "answer": 1,
        "explanation": "Force is measured in newtons (N). One newton accelerates 1 kg at 1 m/s².",
        "difficulty": "easy",
    },
    {
        "topic": "newtons-laws",
        "question": "A net force of 30 N acts on a 6 kg object. What is its acceleration?",
        "options": ["0.2 m/s²", "5 m/s²", "24 m/s²", "36 m/s²"],
        "answer": 1,
        "explanation": "a = F/m = 30/6 = 5 m/s².",
        "difficulty": "medium",
    },
    # Ohm's law
    {
        "topic": "ohm-law",
        "question": "Which formula represents Ohm's law?",
        "options": ["V = IR", "P = IV", "E = mc²", "F = ma"],
        "answer": 0,
        "explanation": "Ohm's law states that voltage equals current multiplied by resistance: V = IR.",
        "difficulty": "easy",
    },
    {
        "topic": "ohm-law",
        "question": "A 12 V battery is connected across a 4 Ω resistor. What current flows?",
        "options": ["0.33 A", "3 A", "8 A", "48 A"],
        "answer": 1,
        "explanation": "I = V/R = 12/4 = 3 A.",
        "difficulty": "medium",
    },
    {
        "topic": "ohm-law",
        "question": "A 10 Ω resistor carries 0.5 A. What is the voltage across it?",
        "options": ["0.05 V", "5 V", "10.5 V", "20 V"],
        "answer": 1,
        "explanation": "V = IR = 0.5 × 10 = 5 V.",
        "difficulty": "medium",
    },
    {
        "topic": "ohm-law",
        "question": "What is the unit of electrical resistance?",
        "options": ["Volt", "Ampere", "Ohm", "Coulomb"],
        "answer": 2,
        "explanation": "Resistance is measured in ohms (Ω).",
        "difficulty": "easy",
    },
    {
        "topic": "ohm-law",
        "question": "Two resistors of 2 Ω and 3 Ω are connected in series. What is the total resistance?",
        "options": ["1.2 Ω", "5 Ω", "6 Ω", "2.5 Ω"],
        "answer": 1,
        "explanation": "In series, resistances add: 2 + 3 = 5 Ω.",
        "difficulty": "medium",
    },
    # Light
    {
        "topic": "light-optics",
        "question": "In which medium does light travel fastest?",
        "options": ["Water", "Glass", "Vacuum", "Diamond"],
        "answer": 2,
        "explanation": "Light travels fastest in a vacuum, at about 3 × 10⁸ m/s.",
        "difficulty": "easy",
    },
    {
        "topic": "light-optics",
        "question": "A light ray hits a mirror at 30° from the normal. At what angle does it reflect?",
        "options": ["30°", "60°", "90°", "120°"],
        "answer": 0,
        "explanation": "The angle of reflection equals the angle of incidence, both measured from the normal: 30°.",
        "difficulty": "easy",
    },
    {
        "topic": "light-optics",
        "question": "Why does light bend when it enters water from air?",
        "options": [
            "It is absorbed by water.",
            "Its speed changes in the new medium.",
            "Water creates a magnetic field.",
            "It always reflects off the surface.",
        ],
        "answer": 1,
        "explanation": "Refraction occurs because light travels at a different speed in water than in air.",
        "difficulty": "medium",
    },
    {
        "topic": "light-optics",
        "question": "Which type of lens converges light rays?",
        "options": ["Concave lens", "Convex lens", "Plane mirror", "Prism"],
        "answer": 1,
        "explanation": "A convex lens is thicker in the middle and converges parallel light rays toward a focal point.",
        "difficulty": "easy",
    },
    {
        "topic": "light-optics",
        "question": "What causes a prism to split white light into a spectrum?",
        "options": [
            "Different colours refract by different amounts.",
            "The prism absorbs all colours equally.",
            "Light slows down to zero inside glass.",
            "The prism creates new colours.",
        ],
        "answer": 0,
        "explanation": "Dispersion occurs because each colour has a slightly different refractive index, so colours bend by different amounts.",
        "difficulty": "hard",
    },
    # Atomic structure
    {
        "topic": "atomic-structure",
        "question": "Which subatomic particle has a positive charge?",
        "options": ["Electron", "Neutron", "Proton", "Photon"],
        "answer": 2,
        "explanation": "Protons are positive, electrons are negative and neutrons are neutral.",
        "difficulty": "easy",
    },
    {
        "topic": "atomic-structure",
        "question": "The atomic number of an element equals its number of…",
        "options": ["Neutrons", "Protons", "Electrons plus neutrons", "Nucleons"],
        "answer": 1,
        "explanation": "The atomic number is the number of protons and identifies the element.",
        "difficulty": "easy",
    },
    {
        "topic": "atomic-structure",
        "question": "In a neutral atom, the number of electrons equals the number of…",
        "options": ["Neutrons", "Protons", "Nuclei", "Isotopes"],
        "answer": 1,
        "explanation": "A neutral atom has no overall charge, so the negative electrons balance the positive protons.",
        "difficulty": "easy",
    },
    {
        "topic": "atomic-structure",
        "question": "Isotopes of an element differ in the number of…",
        "options": ["Protons", "Electrons", "Neutrons", "Energy levels"],
        "answer": 2,
        "explanation": "Isotopes have the same number of protons but different numbers of neutrons.",
        "difficulty": "medium",
    },
    {
        "topic": "atomic-structure",
        "question": "Carbon-14 has 6 protons. How many neutrons does it have?",
        "options": ["6", "8", "14", "20"],
        "answer": 1,
        "explanation": "Mass number = protons + neutrons, so neutrons = 14 − 6 = 8.",
        "difficulty": "medium",
    },
    # Acids and bases
    {
        "topic": "acids-bases",
        "question": "A solution with pH 3 is…",
        "options": ["Acidic", "Neutral", "Basic", "Impossible"],
        "answer": 0,
        "explanation": "A pH below 7 is acidic. pH 3 is more acidic than pH 5.",
        "difficulty": "easy",
    },
    {
        "topic": "acids-bases",
        "question": "What colour does red litmus paper turn in a base?",
        "options": ["Red", "Blue", "Green", "Colourless"],
        "answer": 1,
        "explanation": "Red litmus turns blue in a base; blue litmus turns red in an acid.",
        "difficulty": "easy",
    },
    {
        "topic": "acids-bases",
        "question": "Acid + base → …",
        "options": ["Salt + water", "Acid + water", "Oxygen + salt", "Only hydrogen gas"],
        "answer": 0,
        "explanation": "A neutralisation reaction produces a salt and water.",
        "difficulty": "easy",
    },
    {
        "topic": "acids-bases",
        "question": "Which pH value represents a neutral solution at room temperature?",
        "options": ["0", "5", "7", "14"],
        "answer": 2,
        "explanation": "Pure water is neutral with pH 7 at room temperature.",
        "difficulty": "easy",
    },
    {
        "topic": "acids-bases",
        "question": "Which of these is a strong acid?",
        "options": ["Hydrochloric acid (HCl)", "Sodium hydroxide (NaOH)", "Ammonia (NH₃)", "Pure water"],
        "answer": 0,
        "explanation": "HCl is a strong acid. NaOH and ammonia are bases; pure water is neutral.",
        "difficulty": "medium",
    },
    # Chemical reactions
    {
        "topic": "chemical-reactions",
        "question": "In a chemical equation, the substances on the left of the arrow are the…",
        "options": ["Products", "Reactants", "Catalysts", "Products and reactants"],
        "answer": 1,
        "explanation": "Reactants are the starting materials on the left; products are formed on the right.",
        "difficulty": "easy",
    },
    {
        "topic": "chemical-reactions",
        "question": "The law of conservation of mass states that…",
        "options": [
            "Mass is always lost as heat.",
            "Atoms are created during reactions.",
            "Atoms are rearranged, not created or destroyed.",
            "Only solids have mass.",
        ],
        "answer": 2,
        "explanation": "Atoms are conserved in a chemical reaction; they are rearranged into new substances.",
        "difficulty": "medium",
    },
    {
        "topic": "chemical-reactions",
        "question": "What are the products when methane (CH₄) burns completely in oxygen?",
        "options": ["CO₂ and H₂O", "CO and H₂", "C and O₂", "CH₄ and O₂"],
        "answer": 0,
        "explanation": "Complete combustion of methane produces carbon dioxide and water: CH₄ + 2O₂ → CO₂ + 2H₂O.",
        "difficulty": "medium",
    },
    {
        "topic": "chemical-reactions",
        "question": "What does a catalyst do?",
        "options": [
            "Gets used up in the reaction",
            "Speeds up a reaction without being consumed",
            "Always releases heat",
            "Changes the products formed",
        ],
        "answer": 1,
        "explanation": "A catalyst lowers the activation energy and speeds up the reaction while remaining unchanged overall.",
        "difficulty": "easy",
    },
    {
        "topic": "chemical-reactions",
        "question": "A reaction that releases heat to its surroundings is called…",
        "options": ["Endothermic", "Exothermic", "Isothermal", "Reversible"],
        "answer": 1,
        "explanation": "Exothermic reactions release energy, usually as heat. Endothermic reactions absorb energy.",
        "difficulty": "easy",
    },
    # Cell structure
    {
        "topic": "cell-structure",
        "question": "Which organelle is known as the powerhouse of the cell?",
        "options": ["Nucleus", "Mitochondria", "Ribosome", "Cell membrane"],
        "answer": 1,
        "explanation": "Mitochondria release energy from food through aerobic respiration.",
        "difficulty": "easy",
    },
    {
        "topic": "cell-structure",
        "question": "Which structure is found in plant cells but NOT animal cells?",
        "options": ["Cell membrane", "Nucleus", "Cell wall", "Cytoplasm"],
        "answer": 2,
        "explanation": "Plant cells have a rigid cellulose cell wall. Animal cells do not.",
        "difficulty": "easy",
    },
    {
        "topic": "cell-structure",
        "question": "Which part of the cell contains genetic material and controls activities?",
        "options": ["Nucleus", "Mitochondria", "Cell membrane", "Ribosome"],
        "answer": 0,
        "explanation": "The nucleus contains DNA and directs the cell's activities.",
        "difficulty": "easy",
    },
    {
        "topic": "cell-structure",
        "question": "In which organelle does photosynthesis take place?",
        "options": ["Mitochondria", "Chloroplast", "Nucleus", "Ribosome"],
        "answer": 1,
        "explanation": "Chloroplasts contain chlorophyll and are the site of photosynthesis in plant cells.",
        "difficulty": "easy",
    },
    {
        "topic": "cell-structure",
        "question": "What is the main function of the cell membrane?",
        "options": [
            "Producing proteins",
            "Controlling what enters and leaves the cell",
            "Storing DNA",
            "Making glucose",
        ],
        "answer": 1,
        "explanation": "The cell membrane is selectively permeable and controls the movement of substances in and out of the cell.",
        "difficulty": "medium",
    },
    # Photosynthesis
    {
        "topic": "photosynthesis",
        "question": "What are the main inputs of photosynthesis?",
        "options": [
            "Glucose and oxygen",
            "Carbon dioxide, water and light",
            "Nitrogen and oxygen",
            "Water and glucose",
        ],
        "answer": 1,
        "explanation": "Plants use carbon dioxide, water and light energy to make glucose and oxygen.",
        "difficulty": "easy",
    },
    {
        "topic": "photosynthesis",
        "question": "Which gas is released by photosynthesis?",
        "options": ["Carbon dioxide", "Nitrogen", "Oxygen", "Hydrogen"],
        "answer": 2,
        "explanation": "Oxygen is released as a by-product when water molecules are split.",
        "difficulty": "easy",
    },
    {
        "topic": "photosynthesis",
        "question": "Which pigment makes leaves green and absorbs light?",
        "options": ["Chlorophyll", "Hemoglobin", "Melanin", "Keratin"],
        "answer": 0,
        "explanation": "Chlorophyll absorbs mostly red and blue light and reflects green light.",
        "difficulty": "easy",
    },
    {
        "topic": "photosynthesis",
        "question": "In which part of a plant cell does photosynthesis occur?",
        "options": ["Mitochondria", "Nucleus", "Chloroplast", "Vacuole"],
        "answer": 2,
        "explanation": "Chloroplasts contain chlorophyll and the machinery for photosynthesis.",
        "difficulty": "easy",
    },
    {
        "topic": "photosynthesis",
        "question": "The oxygen released during photosynthesis comes from…",
        "options": ["Carbon dioxide", "Water", "Glucose", "Sunlight"],
        "answer": 1,
        "explanation": "In the light reactions, water molecules are split (photolysis) and oxygen is released.",
        "difficulty": "hard",
    },
    # Digestion
    {
        "topic": "digestion",
        "question": "Where does digestion begin?",
        "options": ["Stomach", "Mouth", "Small intestine", "Large intestine"],
        "answer": 1,
        "explanation": "Digestion begins in the mouth with chewing and salivary amylase.",
        "difficulty": "easy",
    },
    {
        "topic": "digestion",
        "question": "Which enzyme in saliva begins the breakdown of starch?",
        "options": ["Pepsin", "Amylase", "Lipase", "Trypsin"],
        "answer": 1,
        "explanation": "Salivary amylase breaks starch into simpler sugars.",
        "difficulty": "easy",
    },
    {
        "topic": "digestion",
        "question": "Which acid is found in the stomach?",
        "options": ["Sulfuric acid", "Hydrochloric acid", "Citric acid", "Acetic acid"],
        "answer": 1,
        "explanation": "The stomach produces hydrochloric acid to help digest food and kill microbes.",
        "difficulty": "easy",
    },
    {
        "topic": "digestion",
        "question": "Where does most nutrient absorption take place?",
        "options": ["Stomach", "Large intestine", "Small intestine", "Oesophagus"],
        "answer": 2,
        "explanation": "The small intestine's villi provide a large surface area for absorbing nutrients.",
        "difficulty": "medium",
    },
    {
        "topic": "digestion",
        "question": "Which organ produces bile?",
        "options": ["Gallbladder", "Liver", "Pancreas", "Stomach"],
        "answer": 1,
        "explanation": "Bile is produced by the liver and stored in the gallbladder before being released into the small intestine.",
        "difficulty": "medium",
    },
    # Python
    {
        "topic": "python-basics",
        "question": "What is the output of print(3 + 2 * 4)?",
        "options": ["20", "11", "14", "24"],
        "answer": 1,
        "explanation": "Multiplication happens before addition: 2 * 4 = 8, then 3 + 8 = 11.",
        "difficulty": "easy",
    },
    {
        "topic": "python-basics",
        "question": "Which of these creates a list in Python?",
        "options": ["(1, 2, 3)", "[1, 2, 3]", "{1, 2, 3}", "<1, 2, 3>"],
        "answer": 1,
        "explanation": "Square brackets create a list. Parentheses create a tuple, braces create a set or dict.",
        "difficulty": "easy",
    },
    {
        "topic": "python-basics",
        "question": "What does len(\"hello\") return?",
        "options": ["4", "5", "6", "An error"],
        "answer": 1,
        "explanation": "The string 'hello' has five characters, so len returns 5.",
        "difficulty": "easy",
    },
    {
        "topic": "python-basics",
        "question": "Which is a valid Python variable name?",
        "options": ["2name", "class", "student_age", "my-name"],
        "answer": 2,
        "explanation": "Variable names cannot start with a digit, be reserved words, or contain hyphens. student_age is valid.",
        "difficulty": "medium",
    },
    {
        "topic": "python-basics",
        "question": "What numbers does for i in range(3) produce?",
        "options": ["1, 2, 3", "0, 1, 2", "0, 1, 2, 3", "3 only"],
        "answer": 1,
        "explanation": "range(3) starts at 0 and stops before 3, producing 0, 1, 2.",
        "difficulty": "medium",
    },
    # Data structures
    {
        "topic": "data-structures",
        "question": "Which data structure follows First In, First Out (FIFO)?",
        "options": ["Stack", "Queue", "Set", "Dictionary"],
        "answer": 1,
        "explanation": "A queue removes items in the same order they were added — FIFO.",
        "difficulty": "easy",
    },
    {
        "topic": "data-structures",
        "question": "Which data structure follows Last In, First Out (LIFO)?",
        "options": ["Queue", "Stack", "List", "Graph"],
        "answer": 1,
        "explanation": "A stack removes the most recently added item first — LIFO, like a pile of plates.",
        "difficulty": "easy",
    },
    {
        "topic": "data-structures",
        "question": "What is the typical time complexity of accessing a list element by index?",
        "options": ["O(1)", "O(log n)", "O(n)", "O(n²)"],
        "answer": 0,
        "explanation": "Index access in an array/list is constant time, O(1), because the position is calculated directly.",
        "difficulty": "medium",
    },
    {
        "topic": "data-structures",
        "question": "Which structure stores key-value pairs?",
        "options": ["Stack", "Queue", "Dictionary", "Set"],
        "answer": 2,
        "explanation": "A dictionary (map) stores values that are looked up by unique keys.",
        "difficulty": "easy",
    },
    {
        "topic": "data-structures",
        "question": "Which structure automatically keeps only unique values?",
        "options": ["List", "Tuple", "Set", "String"],
        "answer": 2,
        "explanation": "A set stores unique elements, so duplicates are removed.",
        "difficulty": "easy",
    },
    # SQL
    {
        "topic": "sql-basics",
        "question": "Which SQL statement retrieves rows from a table?",
        "options": ["INSERT", "UPDATE", "SELECT", "DELETE"],
        "answer": 2,
        "explanation": "SELECT retrieves data. INSERT adds, UPDATE changes and DELETE removes rows.",
        "difficulty": "easy",
    },
    {
        "topic": "sql-basics",
        "question": "Which clause filters rows in a SQL query?",
        "options": ["ORDER BY", "WHERE", "GROUP BY", "JOIN"],
        "answer": 1,
        "explanation": "WHERE specifies a condition that rows must satisfy to be included.",
        "difficulty": "easy",
    },
    {
        "topic": "sql-basics",
        "question": "What is a primary key?",
        "options": [
            "A key that unlocks the database",
            "A column that uniquely identifies each row",
            "The first column in any table",
            "A password for the database",
        ],
        "answer": 1,
        "explanation": "A primary key uniquely identifies each record and cannot contain duplicate values.",
        "difficulty": "medium",
    },
    {
        "topic": "sql-basics",
        "question": "What does SELECT COUNT(*) FROM students; return?",
        "options": [
            "All student names",
            "The number of rows in the students table",
            "The number of columns in the table",
            "The average score",
        ],
        "answer": 1,
        "explanation": "COUNT(*) counts the rows that match the query — here, all rows in students.",
        "difficulty": "medium",
    },
    {
        "topic": "sql-basics",
        "question": "What is the main purpose of a JOIN?",
        "options": [
            "To sort rows",
            "To combine rows from related tables",
            "To delete duplicate rows",
            "To create a new database",
        ],
        "answer": 1,
        "explanation": "JOIN combines rows from two or more tables using a related column, such as a shared ID.",
        "difficulty": "medium",
    },
    # Tenses
    {
        "topic": "tenses",
        "question": "She ___ to school every day.",
        "options": ["go", "goes", "going", "gone"],
        "answer": 1,
        "explanation": "A daily habit uses the simple present. With 'she', the verb takes -s: goes.",
        "difficulty": "easy",
    },
    {
        "topic": "tenses",
        "question": "I ___ my homework yesterday.",
        "options": ["finish", "finished", "have finished", "will finish"],
        "answer": 1,
        "explanation": "'Yesterday' is a finished past time, so use the simple past: finished.",
        "difficulty": "easy",
    },
    {
        "topic": "tenses",
        "question": "They ___ here since 2020.",
        "options": ["live", "lived", "have lived", "will live"],
        "answer": 2,
        "explanation": "'Since 2020' connects the past to now, so the present perfect is appropriate: have lived.",
        "difficulty": "medium",
    },
    {
        "topic": "tenses",
        "question": "We ___ the museum tomorrow.",
        "options": ["visit", "visited", "will visit", "have visited"],
        "answer": 2,
        "explanation": "'Tomorrow' refers to the future, so use the simple future: will visit.",
        "difficulty": "easy",
    },
    {
        "topic": "tenses",
        "question": "He ___ a book when the phone rang.",
        "options": ["reads", "was reading", "has read", "will read"],
        "answer": 1,
        "explanation": "The past continuous describes an action in progress when another action interrupted it.",
        "difficulty": "medium",
    },
    # Comprehension
    {
        "topic": "comprehension",
        "question": (
            "Passage: Riya missed the bus, so she walked to school and arrived late. "
            "Why did Riya arrive late?"
        ),
        "options": [
            "She woke up late.",
            "She missed the bus and had to walk.",
            "She stopped to meet a friend.",
            "The school opened late.",
        ],
        "answer": 1,
        "explanation": "The passage directly states that she missed the bus and walked, which caused her lateness.",
        "difficulty": "easy",
    },
    {
        "topic": "comprehension",
        "question": (
            "Passage: The library extended its opening hours after students requested more "
            "study space. The change was popular, and attendance rose by 30%. "
            "What is the main idea of the passage?"
        ),
        "options": [
            "Libraries are always quiet.",
            "Extended hours led to increased library use.",
            "Students dislike studying at home.",
            "The library hired new staff.",
        ],
        "answer": 1,
        "explanation": "The passage focuses on the extended hours and the resulting rise in attendance.",
        "difficulty": "medium",
    },
    {
        "topic": "comprehension",
        "question": (
            "Passage: Although the sky was grey, Maya decided to walk to the park without "
            "an umbrella. What can you infer?"
        ),
        "options": [
            "Maya expected it might rain but chose to risk it.",
            "Maya was certain it would not rain.",
            "The park was closed.",
            "Maya forgot where the park was.",
        ],
        "answer": 0,
        "explanation": "The grey sky is a clue that rain was possible. Choosing to go without an umbrella suggests she accepted the risk.",
        "difficulty": "hard",
    },
    {
        "topic": "comprehension",
        "question": (
            "Passage: The scientist's findings were preliminary, so they needed to be "
            "verified by further experiments. What does 'preliminary' most nearly mean?"
        ),
        "options": ["Final", "Early or initial", "False", "Published"],
        "answer": 1,
        "explanation": "Preliminary means early or initial, before final confirmation. The context of 'further experiments' supports this.",
        "difficulty": "medium",
    },
    {
        "topic": "comprehension",
        "question": (
            "Passage: 'Recycling one aluminium can saves enough energy to power a "
            "television for three hours. If every household recycled, the impact would be "
            "enormous.' What is the author's main purpose?"
        ),
        "options": [
            "To entertain readers with a story",
            "To persuade readers that recycling matters",
            "To explain how televisions work",
            "To describe the history of aluminium",
        ],
        "answer": 1,
        "explanation": "The statistic and the call to imagine the impact are persuasive techniques encouraging recycling.",
        "difficulty": "medium",
    },
    # Essay writing
    {
        "topic": "essay-writing",
        "question": "What is the purpose of a thesis statement?",
        "options": [
            "To list every source used",
            "To state the essay's main argument",
            "To summarise the conclusion",
            "To ask the reader a question",
        ],
        "answer": 1,
        "explanation": "The thesis states the central claim that the rest of the essay supports.",
        "difficulty": "easy",
    },
    {
        "topic": "essay-writing",
        "question": "Where does a thesis statement usually appear?",
        "options": [
            "At the end of the introduction",
            "In the middle of the first body paragraph",
            "At the start of the conclusion",
            "Only in the title",
        ],
        "answer": 0,
        "explanation": "The introduction typically ends with the thesis, which frames the essay.",
        "difficulty": "easy",
    },
    {
        "topic": "essay-writing",
        "question": "What is a topic sentence?",
        "options": [
            "The title of the essay",
            "The first sentence of a body paragraph stating its main point",
            "A sentence that lists all sources",
            "The final sentence of the conclusion",
        ],
        "answer": 1,
        "explanation": "A topic sentence announces the focus of a body paragraph and connects to the thesis.",
        "difficulty": "medium",
    },
    {
        "topic": "essay-writing",
        "question": "Which word is a transition showing contrast?",
        "options": ["Therefore", "However", "Additionally", "Finally"],
        "answer": 1,
        "explanation": "'However' signals a contrast. 'Therefore' shows a result, and 'additionally' adds information.",
        "difficulty": "easy",
    },
    {
        "topic": "essay-writing",
        "question": "What should a conclusion do?",
        "options": [
            "Introduce a brand-new argument",
            "Restate the thesis and summarise key points",
            "Present evidence not mentioned earlier",
            "List references in full",
        ],
        "answer": 1,
        "explanation": "A conclusion reinforces the thesis and summarises the main points without introducing new evidence.",
        "difficulty": "medium",
    },
]

QUESTION_BANK: list[dict[str, Any]] = []
for _row in _QUESTION_ROWS:
    _item = dict(_row)
    _item["subject"] = TOPICS[_item["topic"]]["subject"]
    QUESTION_BANK.append(_item)

BANK_BY_TOPIC: dict[str, list[dict[str, Any]]] = {}
for _item in QUESTION_BANK:
    BANK_BY_TOPIC.setdefault(_item["topic"], []).append(_item)

DIFFICULTIES = ("easy", "medium", "hard")
LEVELS = ("School", "College", "Self-learner", "Exam preparation")

STUDY_TIPS = [
    "Use active recall: close the notes and write down what you remember before checking.",
    "Space your practice over several days instead of cramming once.",
    "Explain a concept aloud in simple words — teaching exposes gaps in understanding.",
    "Mix worked examples with independent practice; struggle is part of learning.",
    "Take a short break after 25–30 focused minutes, then review what you learned.",
]


def subject_list() -> list[dict[str, Any]]:
    """Return subjects in their display order."""
    return [SUBJECTS[slug] for slug in SUBJECTS]


def get_subject(slug: str) -> dict[str, Any] | None:
    return SUBJECTS.get(slug)


def get_topic(slug: str) -> dict[str, Any] | None:
    return TOPICS.get(slug)


def topics_for_subject(subject_slug: str) -> list[dict[str, Any]]:
    subject = SUBJECTS.get(subject_slug)
    if not subject:
        return []
    return [TOPICS[slug] for slug in subject["topics"]]


def all_topics() -> list[dict[str, Any]]:
    return list(TOPICS.values())


def topic_name(slug: str) -> str:
    if slug == "mixed":
        return "Mixed review"
    topic = TOPICS.get(slug)
    return topic["title"] if topic else "Unknown topic"


def subject_name(slug: str) -> str:
    subject = SUBJECTS.get(slug)
    return subject["name"] if subject else "General"


def subject_icon(slug: str) -> str:
    subject = SUBJECTS.get(slug)
    return subject["icon"] if subject else "📚"


def subject_color(slug: str) -> str:
    subject = SUBJECTS.get(slug)
    return subject["color"] if subject else "#6C5CE7"


def topic_options(subject_slug: str | None = None) -> dict[str, str]:
    """Mapping of topic slug -> display title, optionally filtered by subject."""
    if subject_slug:
        return {t["slug"]: t["title"] for t in topics_for_subject(subject_slug)}
    return {slug: topic["title"] for slug, topic in TOPICS.items()}
