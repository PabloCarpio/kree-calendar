## ADDED Requirements

### Requirement: Vista de previsualizacion lado a lado
El sistema DEBE mostrar una interfaz grafica que divida la pantalla en dos columnas: izquierda para Propuesta A (metas del usuario) y derecha para Propuesta B (optimizada por el mentor).

#### Scenario: Mostrar previsualizacion tras generacion
- **WHEN** las propuestas se generan exitosamente
- **THEN** el sistema muestra una nueva vista (reemplazando el chat central)
- **AND** la vista esta dividida en dos columnas iguales
- **AND** cada columna muestra un calendario mensual simplificado con las tareas asignadas

#### Scenario: Informacion en cada columna
- **WHEN** el usuario visualiza la previsualizacion
- **THEN** cada columna muestra:
  - Titulo: "Propuesta A: Tu Plan" o "Propuesta B: Plan Optimizado por Kree"
  - Grid del mes actual con numeros de dia
  - Tareas asignadas a cada dia (solo lectura)
  - Resumen inferior con total de tareas y progreso estimado

### Requirement: Botones de accion (Aceptar/Cancelar)
El sistema DEBE proporcionar botones claros para que el usuario acepte una propuesta o vuelva al chat.

#### Scenario: Aceptar Propuesta A
- **WHEN** el usuario hace clic en "Aceptar Propuesta A"
- **THEN** todas las tareas de la Propuesta A se guardan en la base de datos para el mes actual
- **AND** el sistema muestra una confirmacion de guardado exitoso
- **AND** el usuario es redirigido a la vista del calendario mensual

#### Scenario: Aceptar Propuesta B
- **WHEN** el usuario hace clic en "Aceptar Propuesta B"
- **THEN** todas las tareas de la Propuesta B se guardan en la base de datos para el mes actual
- **AND** el sistema muestra una confirmacion de guardado exitoso
- **AND** el usuario es redirigido a la vista del calendario mensual

#### Scenario: Cancelar y volver al chat
- **WHEN** el usuario hace clic en "Cancelar / Volver al Chat"
- **THEN** ninguna tarea se guarda
- **AND** el usuario regresa al chat de planificacion
- **AND** el historial de chat se mantiene intacto
- **AND** el usuario puede pedir ajustes o cambios

### Requirement: Calendario simplificado de solo lectura
El sistema DEBE mostrar un calendario mensual simplificado (sin edicion) en cada columna de la previsualizacion.

#### Scenario: Visualizar tareas en calendario
- **WHEN** el usuario ve la previsualizacion
- **THEN** cada dia del mes muestra las tareas asignadas como etiquetas compactas
- **AND** los dias sin tareas aparecen vacios pero visibles
- **AND** las tareas se muestran con color diferenciado (Propuesta A: blanco/gris, Propuesta B: verde/neon)

#### Scenario: Tooltips de tareas
- **WHEN** el usuario pasa el mouse sobre una tarea en el calendario
- **THEN** aparece un tooltip con el titulo completo y descripcion de la tarea

### Requirement: Mes por defecto (actual)
El sistema DEBE usar el mes actual como destino por defecto para las propuestas, salvo que el usuario especifique otro mes en el chat.

#### Scenario: Usuario no especifica mes
- **WHEN** el usuario pide metas sin mencionar un mes especifico
- **THEN** las propuestas se generan para el mes actual (segun la fecha del sistema)

#### Scenario: Usuario especifica otro mes
- **WHEN** el usuario dice explicitamente "para junio" o "en agosto"
- **THEN** las propuestas se generan para ese mes especifico
- **AND** el sidebar resalta el mes seleccionado
