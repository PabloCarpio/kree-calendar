## ADDED Requirements

### Requirement: Generación de archivo .ics estándar
El sistema DEBE generar un archivo .ics compatible con RFC 5545 y optimizado para importación directa en Google Calendar.

#### Scenario: Exportar calendario mensual
- **WHEN** el usuario confirma la exportación desde la previsualización de eventos
- **THEN** el sistema genera un archivo .ics con todos los eventos del mes
- **AND** cada evento incluye título, fecha/hora de inicio, fecha/hora de fin y descripción
- **AND** el archivo incluye el timezone correcto del sistema local

### Requirement: Previsualización de eventos antes de exportar
El sistema DEBE mostrar una previsualización de los eventos que serán exportados antes de generar el archivo .ics.

#### Scenario: Revisar eventos antes de exportar
- **WHEN** el usuario selecciona "Exportar a Google Calendar"
- **THEN** el sistema muestra una lista preliminar de todos los eventos a exportar
- **AND** el usuario puede confirmar o cancelar la exportación

### Requirement: Descarga local del archivo .ics
El sistema DEBE descargar/guardar el archivo .ics generado en la carpeta local del proyecto (`kree_calendar/exports/` o similar).

#### Scenario: Guardar archivo exportado
- **WHEN** el usuario confirma la previsualización de eventos
- **THEN** el sistema guarda el archivo .ics en la carpeta local
- **AND** muestra una notificación con la ruta del archivo guardado
- **AND** sugiere instrucciones para importar en Google Calendar

### Requirement: Limpieza post-exportación
El sistema DEBE borrar el historial de chat del mes tras una exportación exitosa.

#### Scenario: Reset tras exportación
- **WHEN** el archivo .ics se guarda exitosamente
- **THEN** el sistema elimina el historial de conversación del mes exportado
- **AND** resetea la vista del chat a su estado inicial (lobo Pixel Art, chat en blanco)
