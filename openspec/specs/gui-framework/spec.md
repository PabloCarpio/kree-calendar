## ADDED Requirements

### Requirement: Ventana principal oscura
El sistema DEBE presentar una ventana principal con tema oscuro moderno que sirva como contenedor de todas las vistas de la aplicación.

#### Scenario: Iniciar aplicación
- **WHEN** el usuario ejecuta `main.py`
- **THEN** el sistema abre una ventana de escritorio con tema oscuro
- **AND** establece las dimensiones mínimas recomendadas (1280x720)

### Requirement: Sidebar de navegación
El sistema DEBE incluir un sidebar izquierdo permanente con menú de meses del año y botones de navegación principales.

#### Scenario: Navegar por sidebar
- **WHEN** la aplicación está en ejecución
- **THEN** el sidebar muestra los 12 meses del año en formato de lista/cascada
- **AND** en la parte superior muestra el botón permanente "Seguir Planificando"
- **AND** al hacer clic en un mes, carga el calendario/chat de ese mes

### Requirement: Vista de chat central
El sistema DEBE incluir una vista central de chat limpia con el logo del lobo en arte píxel en la parte superior.

#### Scenario: Mostrar chat
- **WHEN** el usuario inicia la aplicación o presiona "Seguir Planificando"
- **THEN** el área central muestra el recuadro de chat
- **AND** en la parte superior se visualiza el logo de la cabeza de un lobo en Pixel Art
- **AND** el chat muestra mensajes del usuario y respuestas de la IA con distintos estilos visuales

### Requirement: Cambio de vistas central
El sistema DEBE permitir cambiar el contenido del área central entre Chat, Calendario y Perfil sin cerrar la ventana principal.

#### Scenario: Cambiar a vista de calendario
- **WHEN** el usuario selecciona un mes desde el sidebar
- **THEN** el área central cambia a la vista del calendario mensual
- **AND** el sidebar permanece visible

#### Scenario: Cambiar a vista de perfil
- **WHEN** el usuario selecciona la pestaña/opción de perfil
- **THEN** el área central cambia a la vista de perfil con radar y habilidades
- **AND** el sidebar permanece visible

### Requirement: Componentes reutilizables
El sistema DEBE implementar componentes de UI reutilizables para mantener consistencia visual.

#### Scenario: Uso de componentes
- **WHEN** los desarrolladores construyen nuevas vistas
- **THEN** pueden reutilizar componentes desde `src/gui/components/`
- **AND** los componentes incluyen: ChatBox, CalendarGrid, RadarChart, TaskItem, SidebarMenu
