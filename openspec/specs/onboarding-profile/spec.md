## ADDED Requirements

### Requirement: API Key obligatoria en primer inicio
El sistema DEBE solicitar la API Key de OpenCode Go en el primer inicio de la aplicación y NO DEBE permitir el acceso a ninguna funcionalidad hasta que se proporcione una clave válida.

#### Scenario: Primer inicio sin API Key
- **WHEN** el usuario ejecuta la aplicación por primera vez
- **THEN** el sistema muestra una pantalla de onboarding solicitando la API Key
- **AND** el botón "Continuar" está deshabilitado hasta que el campo no esté vacío

#### Scenario: API Key inválida
- **WHEN** el usuario ingresa una API Key y presiona "Continuar"
- **AND** la validación contra la API de OpenCode Go falla
- **THEN** el sistema muestra un mensaje de error indicando que la clave no es válida
- **AND** no permite avanzar al flujo principal

### Requirement: Entrevista de rutina estructurada
El sistema DEBE guiar al usuario a través de una entrevista estructurada para capturar su rutina diaria, horarios de estudio/trabajo, metas a largo plazo y tiempos de descanso obligatorios.

#### Scenario: Completar entrevista de rutina
- **WHEN** el usuario accede por primera vez tras validar la API Key
- **THEN** el sistema presenta un formulario estructurado con secciones: Estudios, Trabajo, Metas del mes, Sueño, Comidas, Descanso
- **AND** al completar y guardar, el sistema persiste los datos en `data/profile.json`

#### Scenario: Validación de campos obligatorios
- **WHEN** el usuario intenta guardar la entrevista de rutina
- **AND** deja campos obligatorios vacíos
- **THEN** el sistema resalta los campos faltantes
- **AND** muestra un mensaje indicando que todos los campos marcados con * son requeridos

### Requirement: Persistencia del perfil de usuario
El sistema DEBE almacenar y recuperar la información del perfil del usuario desde un archivo JSON local (`data/profile.json`).

#### Scenario: Carga de perfil existente
- **WHEN** el usuario inicia la aplicación y ya existe un perfil previamente creado
- **THEN** el sistema carga automáticamente los datos desde `data/profile.json`
- **AND** omite la pantalla de onboarding y muestra la vista principal

#### Scenario: Actualización de perfil
- **WHEN** el usuario modifica su rutina desde la vista de perfil
- **AND** presiona "Guardar cambios"
- **THEN** el sistema actualiza `data/profile.json` con los nuevos valores
- **AND** muestra una confirmación de guardado exitoso
