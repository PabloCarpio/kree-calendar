## ADDED Requirements

### Requirement: Visualización mensual en grid
El sistema DEBE mostrar un calendario mensual completo en formato de grid, donde cada celda represente un día y contenga el número del día y una lista de tareas pendientes.

#### Scenario: Visualizar calendario mensual
- **WHEN** el usuario selecciona un mes desde el sidebar
- **THEN** el sistema muestra el grid del mes correspondiente
- **AND** cada celda de día muestra el número del día
- **AND** debajo del número se listan las tareas asignadas a ese día

### Requirement: Metas cumplidas semanales
El sistema DEBE mostrar un recuadro al final de cada semana (a la derecha del sábado/domingo) que indique la Meta Cumplida Semanal.

#### Scenario: Visualizar meta semanal
- **WHEN** el usuario visualiza un mes con calendario generado
- **THEN** al final de cada fila semanal aparece un recuadro con la meta cumplida de esa semana
- **AND** si no hay meta definida, muestra "Sin meta definida"

### Requirement: Panel de resumen mensual
El sistema DEBE mostrar un panel en la parte inferior del calendario con un Resumen Mensual que detalle el logro global del mes.

#### Scenario: Ver resumen mensual
- **WHEN** el usuario visualiza el calendario completo
- **THEN** en la parte inferior aparece un panel con estadísticas del mes
- **AND** incluye total de tareas, tareas completadas, porcentaje de progreso y habilidades en desarrollo

### Requirement: Edición directa de tareas
El sistema DEBE permitir al usuario hacer clic en cualquier tarea del calendario para editar su texto directamente.

#### Scenario: Editar texto de tarea
- **WHEN** el usuario hace clic en una tarea dentro de una celda de día
- **THEN** el sistema permite editar el texto de la tarea inline o en un modal
- **AND** al confirmar, actualiza la tarea en el calendario y en la base de datos

### Requirement: Cambio de día de tareas
El sistema DEBE permitir al usuario mover una tarea de un día a otro dentro del mismo mes.

#### Scenario: Mover tarea a otro día
- **WHEN** el usuario arrastra o selecciona "Mover" en una tarea
- **THEN** el sistema permite seleccionar otro día del mes
- **AND** al confirmar, reubica la tarea en el nuevo día
- **AND** actualiza la persistencia local

### Requirement: Navegación rápida al chat
El sistema DEBE permitir al usuario regresar al chat de planificación mediante el atajo Ctrl + Enter o el botón "Seguir Planificando" en el sidebar.

#### Scenario: Acceso rápido al chat
- **WHEN** el usuario presiona Ctrl + Enter
- **OR** cuando hace clic en "Seguir Planificando" en el sidebar
- **THEN** el sistema cambia la vista central al chat del mes seleccionado
- **AND** mantiene el sidebar visible
