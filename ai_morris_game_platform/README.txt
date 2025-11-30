    Descripción General

Vivimos en una nueva era: una era en la que la inteligencia artificial (IA) ya no es solo una
herramienta, sino un socio en el pensamiento.

Las mentes más poderosas del futuro no serán las que memoricen más fórmulas, sino aquellas
que aprendan a trabajar inteligentemente con sistemas de IA para pensar, razonar y crear.
En este proyecto final, los estudiantes diseñarán, entrenarán y competirán con su propio
agente inteligente en el juego de Las Nueve Tríplicas (Nine Men’s Morris).

El objetivo no es únicamente construir el agente más fuerte, sino demostrar comprensión
conceptual y capacidad para guiar la IA — colaborar con ella, razonar junto a ella y utilizarla
como una extensión del propio pensamiento.

    Detalles del Proyecto

Este proyecto final deberá realizarse en grupos de estudiantes.
Cada grupo utilizará la plataforma de juego proporcionada, la cual incluye:

• la implementación completa del juego Nine Men’s Morris (9-Morros / Juego de las
Tríplicas)
• las reglas de las tres fases del juego
• el controlador de turnos
• la validación automática de movimientos
• y varios agentes aleatorios (random agents) que sirven como punto de partida

El objetivo del proyecto es convertir el agente ubicado en el archivo mcts_agent en un agente
inteligente, incorporando las mejoras necesarias para hacerlo competitivo y capaz de tomar
decisiones estratégicas utilizando técnicas modernas de inteligencia artificial inspiradas en
AlphaZero, basadas en Monte Carlo Tree Search (MCTS) y entrenamiento mediante selfplay.
Actualmente, este agente ejecuta movimientos legales, pero completamente aleatorios.
Esta misma plataforma será utilizada en el campeonato final, donde los agentes de todos los
grupos competirán entre sí.

1. Objetivo General
El objetivo del proyecto es desarrollar un agente competitivo para 9-Morros que utilice:
• Monte Carlo Tree Search (MCTS)
• variantes como PUCT para guiar la selección de nodos
• self-play para mejorar el desempeño
• y una red neuronal para estimar políticas y/o valor
La meta es que el agente aprenda a jugar mejor que el agente aleatorio y sea capaz de
competir en el torneo final del curso.
2. Plataforma que se proporcionará
• El motor del juego completo (estados, movimientos, capturas, molinos, fases, etc.).
• Agentes aleatorios que seleccionan movimientos legales sin estrategia.
• Una API para permitir que cada grupo implemente su propio agente inteligente.
3. Requisitos del Agente Inteligente
Cada grupo deberá:

A. Implementar un MCTS funcional
    Incluyendo:
        • selección de nodos
        • expansión
        • evaluación mediante simulaciones y red neuronal
        • retro propagación
        • límite de tiempo o de iteraciones por jugada
B. Aplicar técnicas estilo AlphaZero
        Se espera que el grupo implemente los siguientes elementos:
        • uso de PUCT para guiar la selección
        • generación de partidas por self-play
        • almacenamiento de datos (estado, política, resultado)
        • entrenamiento iterativo del agente
    4. Campeonato Final de Agentes
        Al finalizar el proyecto, se organizará un torneo oficial usando la misma plataforma
        proporcionada.
        • Cada agente deberá jugar sin intervención humana.
        • Todos los agentes competirán bajo las mismas condiciones.
        • La estabilidad, robustez y desempeño serán considerados en la evaluación.
    5. Entregables del Proyecto
    A. Presentación Final Técnica donde cada grupo explique:
        • cómo funciona su agente
        • qué técnicas implementaron
        • qué resultados obtuvieron
        • cómo se prepararon para el campeonato
