## ADDED Requirements

### Requirement: Persistencia automatica de tareas al aceptar
El sistema DEBE guardar automaticamente todas las tareas de la propuesta seleccionada en la base de datos SQLite cuando el usuario acepta.

#### Scenario: Guardar tareas masivamente
- **WHEN** el usuario acepta una propuesta (A o B)
- **THEN** el sistema itera sobre todas las tareas de la propuesta
- **AND** cada tarea se inserta en la tabla `tasks` de SQLite via `CalendarEngine.add_task()`
- **AND** todas las tareas se asignan al `calendar_id` del mes y año correspondiente

#### Scenario: Manejo de transacciones
- **WHEN** ocurre un error al guardar una tarea
- **THEN** las tareas ya guardadas permanecen (no hay rollback completo)
- **AND** se muestra un mensaje de error indicando cuantas tareas se guardaron exitosamente

### Requirement: Actualizacion del calendario tras aceptar
El sistema DEBE actualizar la vista del calendario inmediatamente despues de guardar las tareas.

#### Scenario: Redireccion a calendario mensual
- **WHEN** las tareas se guardan exitosamente
- **THEN** el sistema cambia la vista central al calendario del mes correspondiente
- **AND** el calendario muestra las nuevas tareas recien guardadas
- **AND** el sidebar resalta el mes activo

### Requirement: Limpieza tras aceptar
El sistema DEBE limpiar el estado temporal de la previsualizacion despues de aceptar o cancelar.

#### Scenario: Limpiar propuestas temporales
- **WHEN** el usuario acepta o cancela la previsualizacion
- **THEN** las propuestas temporales se descartan de la memoria
- **AND** el chat no muestra las propuestas anteriores si el usuario vuelve a generar nuevas
