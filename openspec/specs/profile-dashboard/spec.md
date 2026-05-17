## ADDED Requirements

### Requirement: Vista de perfil estilo ficha RPG
El sistema DEBE mostrar la ficha técnica del usuario en la pestaña de perfil con estética de personaje de RPG de negocios en modo oscuro.

#### Scenario: Acceder a perfil
- **WHEN** el usuario selecciona la pestaña de perfil desde la navegación
- **THEN** el sistema muestra una interfaz maquetada con modo oscuro
- **AND** presenta los datos del usuario: nombre, rutina, metas a largo plazo

### Requirement: Gráfico de radar de 8 ejes (mockup)
El sistema DEBE mostrar un gráfico de radar / araña de 8 ejes como representación visual del estado actual del usuario.

#### Scenario: Visualizar radar de habilidades
- **WHEN** el usuario visualiza la pestaña de perfil
- **THEN** el sistema muestra un gráfico de radar con 8 ejes etiquetados
- **AND** los ejes son: Disciplina, Mentalidad de Crecimiento, Inteligencia Social, Control Emocional, Ambición/Visión, Responsabilidad Financiera, Salud y Energía, Integridad
- **AND** en la fase inicial el radar es un mockup visual estático (valores predefinidos o aleatorios de demostración)

### Requirement: Edición de datos de perfil
El sistema DEBE permitir al usuario editar su rutina, metas y datos personales desde la vista de perfil.

#### Scenario: Modificar perfil
- **WHEN** el usuario hace clic en "Editar perfil"
- **THEN** el sistema habilita los campos de edición
- **AND** al guardar, persiste los cambios en `data/profile.json`
