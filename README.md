Tarea 3 – Contenedores Docker, parametrización y recuperación de versiones

Estudiante: Evelyn Valencia
Proyecto: Portal de pedidos – Comercial Andina

1. Objetivo

Implementar y desplegar dos versiones de una aplicación mediante contenedores Docker, utilizando una misma imagen parametrizada mediante variables de entorno.

Se implementó la ruta HTTP /pedidos/limite, que permite consultar el límite de pedidos según la versión de la aplicación y la configuración del entorno.

2. Implementación

Se desarrollaron dos versiones:

Versión	Límite predeterminado
1.0	10 pedidos
2.0	20 pedidos

La variable LIMITE_PEDIDOS permite personalizar el límite y tiene prioridad sobre el valor predeterminado.

Variables utilizadas:

APP_VERSION: identifica la versión de la aplicación.
APP_ENV: identifica el entorno de ejecución.
LIMITE_PEDIDOS: establece el límite personalizado.
MAINTENANCE_MODE: controla el modo de mantenimiento.
PORT: establece el puerto de escucha.

El modo de mantenimiento se mantiene desactivado.

Endpoints
Ruta	Función
/	Información de la aplicación
/salud	Comprueba el estado del servicio
/pedidos/limite	Consulta el límite de pedidos
3. Archivos de configuración
Dockerfile: define la imagen Python 3.12, parametriza APP_VERSION, establece el puerto 8080 y ejecuta la aplicación con un usuario no privilegiado.
.dockerignore: evita incorporar archivos y directorios innecesarios al contexto de construcción.
.github/workflows/docker-image.yml: automatiza las pruebas unitarias, construcción, validación HTTP y publicación de imágenes en GitHub Container Registry (GHCR).

Las imágenes se identifican mediante etiquetas de versión y SHA del commit. La publicación utiliza GITHUB_TOKEN, sin almacenar credenciales personales en el repositorio.

4. Pruebas realizadas

Se ejecutaron las pruebas unitarias mediante:

powershell
python -m unittest discover -s tests -v


Resultado: 7 pruebas aprobadas, 0 errores.

También se verificaron los límites:

Configuración	Resultado
APP_VERSION=1.0	10 pedidos
APP_VERSION=2.0	20 pedidos
APP_VERSION=2.0 y LIMITE_PEDIDOS=5	5 pedidos

Se validaron los endpoints /salud y /pedidos/limite mediante solicitudes HTTP.

5. Publicación en GHCR

Repositorio de imágenes:

ghcr.io/evelynneny/valencia_evelyn_tarea3

Imagen	Etiqueta	Digest SHA-256
Versión 1.0	1.0	sha256:bce0b4aa533029bb0e7bd96a572bd6e446aa51f539007ff93913d6ba7c6e7cf9
Versión 2.0	2.0	sha256:9429ac4706323919def5fb6082fb1a30c4e25ab29dbc51f102b0b83994483d2c

Las imágenes fueron construidas, validadas y publicadas mediante GitHub Actions.

Ejecuciones de publicación:

https://github.com/evelynNeny/Valencia_Evelyn_Tarea3/actions

6. Ejecución de contenedores y recuperación

Se ejecutaron dos contenedores simultáneamente desde las imágenes publicadas en GHCR:

pedidos-dev: puerto 8081.
pedidos-test: puerto 8082.
Resultados antes y después del rollback
Escenario	Desarrollo (dev)	Pruebas (test)
Inicial	v2.0 – 5 pedidos	v2.0 – 20 pedidos
Después del rollback	v2.0 – 5 pedidos	v1.0 – 10 pedidos
Evidencias HTTP

Desarrollo:

text
GET http://localhost:8081/pedidos/limite

version: 2.0
entorno: dev
limite_pedidos: 5


Pruebas, antes de la recuperación:

text
GET http://localhost:8082/pedidos/limite

version: 2.0
entorno: test
limite_pedidos: 20


Pruebas, después de la recuperación:

text
GET http://localhost:8082/pedidos/limite

version: 1.0
entorno: test
limite_pedidos: 10

Procedimiento de rollback

Para recuperar la versión anterior de pruebas se ejecutó:

powershell
docker rm -f pedidos-test

powershell
docker run -d --name pedidos-test -p 8082:8080 -e APP_ENV=test -e MAINTENANCE_MODE=false ghcr.io/evelynneny/valencia_evelyn_tarea3:1.0


Posteriormente se verificaron ambos entornos mediante solicitudes HTTP.

El contenedor pedidos-dev permaneció en la versión 2.0 con su límite personalizado de 5 pedidos.

No fue necesario reconstruir la imagen ni modificar el contenedor de desarrollo.

Limitación del rollback

La recuperación de la imagen restaura la versión anterior de la aplicación, pero no revierte automáticamente cambios en bases de datos, estructuras o datos persistentes. Estos cambios requieren estrategias independientes de migración y recuperación.

7. Conclusión

Se implementó satisfactoriamente la parametrización de versiones mediante Docker, la automatización de pruebas y publicación en GHCR y la ejecución simultánea de diferentes entornos.

Se comprobó que la variable LIMITE_PEDIDOS permite personalizar los límites sin construir imágenes independientes para cada entorno.

Finalmente, se demostró la recuperación de la versión 1.0 exclusivamente en el entorno de pruebas, manteniendo desarrollo en la versión 2.0.

8. Repositorio

https://github.com/evelynNeny/Valencia_Evelyn_Tarea3