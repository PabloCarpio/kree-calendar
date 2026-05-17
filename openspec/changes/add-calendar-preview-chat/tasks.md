## 1. AI Prompt Engineering y Parsing

- [x] 1.1 Actualizar el System Prompt en `ai_client.py` para incluir instrucciones de generacion de propuestas JSON (Propuesta A y Propuesta B) tras la negociacion de metas
- [x] 1.2 Implementar funcion de deteccion de finalizacion de metas (explicita: "listo", "eso es todo", "genera"; implicita: la IA pregunta confirmacion)
- [x] 1.3 Implementar parser JSON robusto en `ai_client.py` que extraiga `proposal_a` y `proposal_b` de la respuesta de la IA, manejando JSON envuelto en texto o texto adicional
- [x] 1.4 Implementar validacion de tareas parseadas (dia valido segun mes, titulo no vacio)

## 2. Vista de Previsualizacion de Calendarios (Split-View)

- [x] 2.1 Crear `src/gui/views/calendar_preview_view.py` — vista principal de previsualizacion con layout de dos columnas (Propuesta A / Propuesta B)
- [x] 2.2 Crear componente `src/gui/components/calendar_preview_grid.py` — calendario mensual simplificado de solo lectura con tareas mostradas como etiquetas compactas
- [x] 2.3 Implementar tooltips al pasar el mouse sobre tareas en el calendario de previsualizacion
- [x] 2.4 Crear panel de resumen inferior para cada propuesta (total de tareas, dias ocupados)

## 3. Acciones de Aceptar/Cancelar

- [x] 3.1 Implementar boton "Aceptar Propuesta A" que guarde todas las tareas de la Propuesta A en SQLite via `CalendarEngine.add_task()`
- [x] 3.2 Implementar boton "Aceptar Propuesta B" que guarde todas las tareas de la Propuesta B en SQLite via `CalendarEngine.add_task()`
- [x] 3.3 Implementar boton "Cancelar / Volver al Chat" que descarte las propuestas temporales y regrese al chat sin guardar
- [x] 3.4 Implementar dialogo de confirmacion de guardado exitoso con redireccion a la vista del calendario mensual

## 4. Integracion con Chat y Main Window

- [x] 4.1 Modificar `_handle_chat_send` en `main_window.py` para detectar cuando la IA responde con propuestas JSON y mostrar la vista de previsualizacion automaticamente
- [x] 4.2 Modificar `chat_view.py` para mostrar un indicador visual cuando se estan generando las propuestas (spinner o mensaje de "Kree esta organizando tu mes...")
- [x] 4.3 Integrar la navegacion desde la vista de previsualizacion hacia el calendario mensual tras aceptar
- [x] 4.4 Integrar la navegacion desde la vista de previsualizacion hacia el chat tras cancelar

## 5. Flujo de Mes y Contexto

- [x] 5.1 Implementar logica para determinar el mes destino (actual por defecto, o especificado por el usuario en el chat)
- [x] 5.2 Actualizar el sidebar para resaltar el mes activo cuando se navega a la previsualizacion o al calendario tras aceptar
- [x] 5.3 Asegurar que las tareas se guarden con el `calendar_id` correcto del mes destino

## 6. Testing y Validacion

- [x] 6.1 Crear test unitario para el parser JSON (`tests/test_proposal_parser.py`) usando respuestas de ejemplo
- [x] 6.2 Crear test de integracion que simule el flujo completo: chat → generacion → previsualizacion → aceptar → verificacion en base de datos
- [x] 6.3 Probar flujo de cancelar y verificar que no se guarden tareas
- [x] 6.4 Probar que la vista de previsualizacion se muestra correctamente con datos de prueba
