# Evaluación Sumativa 4.2 - Desarrollo de Software para Hardware (DCSH01)

## Información del Estudiante
* **Nombre:** [Escribe Aquí Tu Nombre Completo]
* **Asignatura:** Desarrollo de Software para Hardware (DCSH01)
* **Institución:** INACAP
* **Fecha de Entrega:** Junio 2026

## Descripción del Proyecto
Este proyecto consiste en una aplicación web interactiva desarrollada con **Flask** que actúa como un panel de monitoreo geométrico. El sistema está estructurado para simular la recepción de coordenadas espaciales **X e Y** provenientes de una aplicación móvil (APK), procesando la información en el backend para visualizar los datos en tiempo real sobre una matriz digital de 4x4.

## Estructura de Navegación Circular
La plataforma implementa tres vistas independientes y completamente conectadas entre sí, permitiendo una navegación fluida en anillo:
1. **Vista Principal:** Presentación formal del proyecto, datos del alumno y despliegue de la matriz base con indicación de celdas activas.
2. **Visualización Creativa 1 (Radar):** Representación esférica alternativa estilo pantalla de radar/sonar, transformando la matriz mediante CSS puro.
3. **Visualización Creativa 2 (Panel Industrial):** Tabla de criticidad de sensores que traduce las coordenadas de la APK en estados lógicos de alerta (`OK` / `CRÍTICO`).

## Restricciones de Desarrollo Cumplidas (Rúbrica)
* **Sin JavaScript:** Toda la lógica de renderizado dinámico se resolvió mediante estructuras de control nativas de Jinja en el backend.
* **Estilos en el Head:** De acuerdo a la pauta, el código CSS fue insertado estrictamente dentro de la etiqueta `<head>` de los archivos HTML.
* **Uso exclusivo de IDs:** Los selectores CSS se aplicaron de forma única mediante atributos `id`, omitiendo por completo el uso de clases (`.`).
* **Configuración de Red:** El servidor se configuró en modo NAT con Reenvío de Puertos (Port Forwarding), garantizando un entorno aislado y seguro.

## Referencias y Aportes
* *Visualización de datos y lógica base:* Desarrollo 100% de autoría propia basado en los requerimientos creativos de la pauta.
*(Nota: Si usaste ideas o repositorios de algún compañero para las vistas alternativas como sugiere la sección 4.2 de la pauta, escribe sus nombres o enlaces aquí; de lo contrario, deja esta nota de autoría propia).*
