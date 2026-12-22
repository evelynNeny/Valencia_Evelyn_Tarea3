Tarea 2 – Automatización CI/CD y control de entrega
1. Objetivo

Implementar comprobaciones automáticas en el portal de pedidos de Comercial Andina mediante GitHub Actions, incorporando un modo de mantenimiento y una validación de disponibilidad antes de autorizar la entrega de la aplicación.

2. Implementación del modo de mantenimiento

Se incorporó la variable de entorno MAINTENANCE_MODE en la aplicación Python.

La ruta /salud presenta los siguientes comportamientos:

Configuración	Código HTTP	Estado
false	200	activo
No definida	200	activo
true	503	mantenimiento
3. Pruebas automatizadas

Se utilizaron pruebas unitarias con la biblioteca unittest de Python.

Comando para ejecutar las pruebas localmente:

powershell
python -m unittest discover -s tests -v


Las pruebas verifican el comportamiento de la aplicación y las condiciones de respuesta.

4. Pipeline de GitHub Actions

Se actualizó el workflow .github/workflows/ci.yml para automatizar las siguientes actividades:

Validación de infraestructura mediante Bicep.
Ejecución de pruebas unitarias de Python.
Generación del artefacto de la aplicación comprobada.
Recuperación del mismo artefacto en un job posterior.
Ejecución de la aplicación recuperada.
Comprobación de la ruta /salud, verificando HTTP 200 y estado activo.
Control de entrega mediante dependencias entre jobs (needs).

Se incorporó workflow_dispatch para permitir ejecuciones manuales desde la rama main.

5. Evidencia de las ejecuciones
Escenario 1: Mantenimiento activado

Configuración: MAINTENANCE_MODE=true.

Resultado esperado:

Las pruebas unitarias finalizan satisfactoriamente.
La aplicación se recupera desde el artefacto generado.
La comprobación de entrega recibe HTTP 503.
El job de comprobación falla y bloquea la publicación posterior.

Enlace a la ejecución: https://github.com/evelynNeny/Valencia_Evelyn_Tarea2/actions/runs/51160901345

Escenario 2: Mantenimiento desactivado

Configuración: MAINTENANCE_MODE=false.

Resultado:

Las pruebas unitarias finalizan satisfactoriamente.
La aplicación se ejecuta desde el artefacto recuperado.
La ruta /salud responde HTTP 200.
El estado devuelto es activo.
El pipeline finaliza satisfactoriamente.

Enlace a la ejecución: https://github.com/evelynNeny/Valencia_Evelyn_Tarea2/actions/runs/51161210563

6. Análisis del resultado

Las pruebas unitarias pueden ser satisfactorias mientras la comprobación de entrega falla porque ambas validaciones tienen objetivos diferentes.

Las pruebas unitarias comprueban funciones y comportamientos individuales del código. En cambio, la comprobación de entrega ejecuta la aplicación recuperada desde el artefacto y verifica que esté disponible para recibir pedidos.

Cuando MAINTENANCE_MODE=true, la aplicación responde HTTP 503. Por esta razón, aunque las pruebas unitarias sean satisfactorias, la entrega queda bloqueada.

Cuando MAINTENANCE_MODE=false, la aplicación responde HTTP 200 con estado activo, permitiendo superar la comprobación de entrega.

7. Control de entrega y laboratorio AZ-400

La dependencia entre los jobs mediante needs funciona como una condición de control o release gate.

Este mecanismo impide avanzar con la publicación cuando las validaciones anteriores no son satisfactorias.

Este ejercicio tiene un alcance académico y de laboratorio. No realiza un despliegue en Azure ni sustituye los procesos de aprobación humana.

8. Estado final

El modo de mantenimiento queda desactivado mediante:

text
MAINTENANCE_MODE=false


El pipeline queda preparado para continuar con las siguientes actividades del proyecto.