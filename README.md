# Proyecto SCRUM - MotoRápido
El proyecto se planifica con el marco de trabajo **SCRUM**. En el primer Sprint se desarrolla un incremento funcional que permite registrar clientes y motos, abrir órdenes de servicio y consultar su estado por placa.

Es una aplicación de consola en **Python** que funciona sin conexión a internet, guarda la información en un archivo **JSON**, muestra mensajes claros y valida las placas para evitar errores y registros duplicados.
## Índice
- [Integrantes y roles](#integrantes-y-roles)
- [Visión del proyecto](#visíón-del-proyecto)
- [Objetivos generales](#objetivos-generales)
- [Documentación épicas](#documentación)
- [Historias de usuario](#historia-de-usuario)
- [Ceremonias de SCRUM](#ceremonias-de-scrum)
- [Estructura del proyecto](#estructura-del-proyecto)
## Integrantes y roles

| Rol | Integrante | Responsabilidad |
|---|---|---|
| Product Owner | Karin Yarely Hernández Hormiga | Representa a Don Hernán, mantiene y prioriza el Product Backlog, y acepta o rechaza las historias de usuario en la Sprint Review. |
| Scrum Master | Jorge Andres Santafe Guerrero | Facilita las ceremonias de SCRUM, registra los impedimentos y ayuda a resolverlos. |
| Equipo de desarrollo | Rasmir Eduardo Rincon Torrado| Construye en Python el incremento funcional del Sprint 1. |


## Visíón del proyecto

Desarrollar un sistema de gestión para el taller de motos MotoRápido que permita digitalizar el registro de clientes, motocicletas y órdenes de servicio, facilitando el seguimiento del estado de cada reparación y la asignación de mecánicos.
El sistema busca reemplazar el registro manual en cuadernos, evitar la pérdida de información y mejorar la atención al cliente, permitiendo a Don Hernán y su equipo administrar el taller de manera organizada, sencilla y eficiente.

## Objetivos generales

Diseñar y desarrollar un sistema de gestión de órdenes de servicio para MotoRápido, utilizando Python y almacenamiento en archivos JSON, que permita registrar clientes, motocicletas y órdenes de servicio, consultar el estado de las reparaciones y organizar la información del taller sin depender de conexión a internet.

## Documentación

| Código | Categoría / Módulo         | Épica                          | Descripción                                                                                                    | Prioridad |
| ------ | -------------------------- | ------------------------------ | -------------------------------------------------------------------------------------------------------------- | --------- |
| E1     | Registro y administración  | Gestión de clientes            | Registrar y consultar los datos personales de los clientes.                                                    | ALTA      |
| E2     | Registro y administración  | Gestión de motocicletas        | Registrar motos, validar placas y asociarlas a sus propietarios.                                               | ALTA      |
| E3     | Operación del taller       | Gestión de órdenes de servicio | Registrar el ingreso de motocicletas, describir fallas y asignar mecánicos.                                    | ALTA      |
| E4     | Operación del taller       | Seguimiento de reparaciones    | Consultar y actualizar los estados de las motocicletas durante el proceso de reparación.                       | ALTA      |
| E5     | Gestión económica          | Repuestos y facturación        | Registrar repuestos utilizados, cantidades, precios y mano de obra para calcular los totales.                  | MEDIA     |
| E6     | Consulta y seguimiento     | Historial de motocicletas      | Consultar los servicios y reparaciones anteriores de cada motocicleta.                                         | MEDIA     |
| E7     | Gestión administrativa     | Reportes del taller            | Consultar ingresos, entregas, facturación diaria y motocicletas pendientes por más de tres días.               | BAJA      |
| E8     | Gestión tecnológica        | Almacenamiento de información  | Guardar y conservar la información del sistema mediante archivos JSON, sin perder datos al cerrar el programa. | ALTA      |
| E9     | Seguridad y administración | Control de usuarios y permisos | Gestionar los permisos de Laura, los mecánicos y Don Hernán según sus responsabilidades.                       | MEDIA     |



## Historia de usuario

#### HU-01 · Registrar cliente y moto

**Como** recepcionista del mostrador (Laura)

**Quiero** registrar los datos del cliente y de su moto en el sistema.

**Para** dejar de depender del cuaderno y que la información no se moje, no se pierda ni sea ilegible

#### **Criterios de aceptación**

1. Dado que registró el cliente, el sistema pide nombre, cédula y celular, y no permite guardar si falta alguno.
2. Dado que registró una moto, el sistema pide placa, marca, modelo y kilometraje de ingreso y la asocia a un cliente existente.
3. Dado que escribo una placa que no cumple el formato colombiano (3 letras, 2 números y 1 letra, por ejemplo ABC12D), el sistema rechaza el dato con un mensaje claro y me deja corregirlo.
4. Dado que intento registrar una placa que ya existe, el sistema no la guarda y me informa que esa moto ya está registrada.
5. Dado que cierro el programa, al volver a abrirlo, los clientes y motos registrados siguen ahí (guardados en el archivo JSON, sin necesidad de internet).

**Prioridad**: Alta - **Estimación:** 5 puntos

#### Chequeo INVEST

- **Independiente:** No depende de ninguna otra historia; es la base de las demás.
- **Negociable:** El orden y la redacción de los campos se pueden ajustar con Don Hernán.
- **Valiosa:** Elimina el cuaderno, que es el origen del problema.
- **Estimable:** Alcance acotado (dos entidades, validaciones y persistencia).
- **Pequeña (Small):** cabe en el sprint junto con las otras dos.
- **Testeable:** Cada criterio se puede probar con datos válidos e inválidos.
---
#### HU-02 · Abrir orden de servicio y asignar mecánico

**Como** recepcionista del mostrador (Laura)

**Quiero** abrir una orden de servicio para una moto registrada, describiendo la falla y asignándola a uno de los tres mecánicos.

**Para** que nadie tenga dudas de qué moto tiene cada mecánico y el trabajo quede formalmente registrado desde que la moto llega.

#### **Criterios de aceptación**

1.  Dado que selecciono una moto registrada (por placa), el sistema me permite crear una orden con la descripción del problema y la fecha de ingreso automática**.**
2. Dado que abro la orden, el sistema me obliga a asignarla a uno de los tres mecánicos, y no permite guardarla sin mecánico.
3. Dado que se crea la orden, su estado inicial es **"Recibida"**.
4. Dado que intento abrir una orden para una placa que no está registrada, el sistema me avisa con un mensaje claro y me ofrece registrar primero la moto.
5. Dado que cierro y vuelvo a abrir el programa, la orden y su mecánico asignado se conservan.

**Prioridad**: Alta - **Estimación:** 5 puntos

#### Chequeo INVEST

- **Independiente:** Solo requiere que exista una moto (HU-01), sin acoplarse al resto del flujo.
- **Negociable:** La forma de elegir al mecánico (lista enumerada, nombre) se puede discutir.
- **Valiosa:** Resuelve el "nadie sabe qué mecánico tiene cada moto".
- **Estimable:** Una entidad nueva con reglas simples.
- **Pequeña:** No incluye repuestos, cobros ni cambios de estado.
- **Testeable:** Se verifica con órdenes con y sin mecánico y con placas existentes e inexistentes.
---
#### HU-03 · Consultar el estado de una moto por placa y actualizarlo

**Como** recepcionista del mostrador (Laura) y mecánico de taller

**Quiero** buscar una moto por su placa para ver su estado actual, y que el mecánico asignado pueda cambiarlo (Recibida → Diagnóstico → Reparación → Lista → Entregada)

**Para** responder de inmediato “¿Ya está mi moto?”, sin interrumpir el trabajo ni llamar a nadie, y que Don Hernán sepa qué va cada moto.

#### **Criterios de aceptación**

1. Dado que ingresó una placa válida con una orden activa, el sistema muestra el estado actual, el mecánico asignado y la fecha de ingreso.
2. Dado que soy mecánico, solo puedo cambiar el estado de las motos que tengo asignadas; si intento cambiar otra, el sistema lo impide con un mensaje claro.
3. Dado que cambio el estado, el sistema solo permite avanzar en el orden del flujo (Recibida → Diagnóstico → Reparación → Lista → Entregada) y rechaza saltos o retrocesos.
4. Dado que busco una placa mal escrita o inexistente, el sistema muestra un mensaje comprensible para alguien poco familiarizado con computadores, sin errores técnicos.
5. Dado que cambio un estado y cierro el programa, al reabrirlo el nuevo estado sigue guardado.

**Prioridad**: Alta - **Estimación:** 8 puntos

#### Chequeo INVEST

- **Independiente:** depende de que existan órdenes, pero su valor (consultar y actualizar) se entrega por sí solo.
- **Negociable:** la presentación de pantalla y la forma de identificar al mecánico se pueden ajustar.
- **Valiosa:** acaba con las llamadas de clientes y da visibilidad del avance real.
- **Estimable:** flujo lineal de cinco estados con una regla de permisos.
- **Pequeña:** deja fuera historial, repuestos y reportes (Sprint 2).
- **Testeable:** cada transición válida, inválida y de permisos se prueba de forma directa.
---
#### HU-04 · Guardar la información sin depender de internet
**Como** dueño del taller (Don Hernán)

**Quiero** que toda la información del sistema (clientes, motos y órdenes) se guarde automáticamente en un archivo del computador

**Para** no perder nunca un dato, aunque se cierre el programa, se apague el equipo o se caiga el internet

#### **Criterios de aceptación**

1. Dado que registro o modifico un cliente, una moto o una orden, el sistema lo guarda de inmediato en el archivo JSON, sin que yo tenga que pedirlo.
2. Dado que cierro el programa (o el computador se apaga) y lo vuelvo a abrir, todos los datos siguen ahí, tal como los dejé.
3. Dado que no hay conexión a internet, el sistema funciona igual, porque todo se guarda y se lee localmente.
4. Dado que es la primera vez que se ejecuta y el archivo JSON no existe, el sistema lo crea vacío y arranca sin errores.
5. Dado que el archivo está dañado o no se puede leer, el sistema muestra un mensaje claro, sin errores técnicos, y no borra ni sobrescribe los datos existentes.

**Prioridad**: Alta - **Estimación:** 3 puntos

#### Chequeo INVEST

- **Independiente:** es la base técnica de las demás historias y no depende de ninguna.
- **Negociable:** el nombre, la ubicación del archivo y si se hace copia de respaldo se pueden discutir con Don Hernán.
- **Valiosa:** resuelve directamente el problema de las hojas que se pierden y la exigencia de "no perder la información".
- **Estimable:** es una lectura y escritura de JSON con manejo de errores, de alcance claro.
- **Pequeña:** no incluye copias de seguridad en la nube ni exportaciones.
- **Testeable:** se prueba cerrando el programa, borrando el archivo y corrompiéndolo a propósito.
**MotoRápido** es un sistema de gestión de órdenes de servicio para el taller de motos de Don Hernán. Busca reemplazar el cuaderno donde hoy se registran las motos, que puede mojarse, perderse o resultar ilegible, y facilitar la respuesta a la pregunta más frecuente de los clientes: «¿Ya está mi moto?».

# Proyecto SCRUM - MotoRápido
**MotoRápido** es un sistema de gestión de órdenes de servicio para el taller de motos de Don Hernán. Busca reemplazar el cuaderno donde hoy se registran las motos, que puede mojarse, perderse o resultar ilegible, y facilitar la respuesta a la pregunta más frecuente de los clientes: «¿Ya está mi moto?».

El proyecto se planifica con el marco de trabajo **SCRUM**. En el primer Sprint se desarrolla un incremento funcional que permite registrar clientes y motos, abrir órdenes de servicio y consultar su estado por placa.

Es una aplicación de consola en **Python** que funciona sin conexión a internet, guarda la información en un archivo **JSON**, muestra mensajes claros y valida las placas para evitar errores y registros duplicados.

# Integrantes y roles

| Rol | Integrante | Responsabilidad |
|---|---|---|
| Product Owner | Karin Yarely Hernández Hormiga | Representa a Don Hernán, mantiene y prioriza el Product Backlog, y acepta o rechaza las historias de usuario en la Sprint Review. |
| Scrum Master | Jorge Andres Santafe Guerrero | Facilita las ceremonias de SCRUM, registra los impedimentos y ayuda a resolverlos. |
| Equipo de desarrollo | Rasmir Eduardo Rincon Torrado| Construye en Python el incremento funcional del Sprint 1. |

# Ceremonias de SCRUM
## Sprint Planing

Reunión inicial sprint 1, en la que el equipo revisó las epicas e historias de usuario del Product Backlog, definió el objetivo del sprint (Sprint Goal), selecciono las historias a las que se comprometio y se divieron en tareas al responsable de desarrollo.

## Historias comprometidas
- Registrar el cliente y su moto.
- Abrir una orden de servicio.
- Consultar el estado de una moto por placa.

# Daily Standups

## Daily 1 [15 de diciembre del 2026]
| Integrante | ¿Qué hizo? | ¿Qué hará? 
|---|---|---|
| Karin Yarely Hernández Hormiga (Product Owner) | Definio la vision y objetivos a cumplir |Despues realizara la épicas e historias de usuario | 
| Jorge Andres Santafe Guerrero (Scrum Master) |La creacíon inicial del tablero en GitHub Project |En la proxima daily revisar las historias de usuario| |
| Rasmir Eduardo Rincon Torrado (Desarrollo) |Creación del repositorio de GitHub | Creación del archivo.gitignore | 

![daily-1](images/product-owner-daily1.png)
![daily-1](images/scrum-master-daily1.webp)
![daily-1](images/development-daily-1.webp)
![daily-1](images/daily1-reunion.webp)

## Daily 2 [15 de diciembre del 2026]
| Integrante | ¿Qué hizo? | ¿Qué hará? 
|---|---|---|
| Karin Yarely Hernández Hormiga (Product Owner) | Definio las epicas e historias de usuario |Agregarla la información al README y backlog | 
| Jorge Andres Santafe Guerrero (Scrum Master) |Asignarle las tareas a realizar al desarrolador  | Socializar si las funcionalidades que se estan ejecutando|
| Rasmir Eduardo Rincon Torrado (Desarrollo) |Empezo realizando las tareas del primer sprint HU-04 y HU-01 ya que tenian una prioridad XL(Alta)| Socializar sobre las funcionalidades que creo

![daily-2](images/product-owner-daily2-commit.png)
![daily-2](images/product-owner-daily2.png)
![daily-2](images/scrum-master-daily2.png)
![daily-2](images/scrum-master-calendar-daily2.png)
![daily-2](images/development-daily2.png)
![daily-2](images/development-comment-daily2.png)
![daily-2](images/development-branch-daily2.webp)
![daily-2](images/development-commit-daily2.png)
![daily-2](images/development-gitignore-daily2.png)

## Daily 3 [16 de diciembre del 2026]
| Integrante | ¿Qué hizo? | ¿Qué hará? 
|---|---|---|
| Karin Yarely Hernández Hormiga (Product Owner) | Revisión de avances del proyecto| 
| Jorge Andres Santafe Guerrero (Scrum Master) |Supervisión de avances en las tareas | 
| Rasmir Eduardo Rincon Torrado (Desarrollo) |Completar las nuevas tareas asignadas| 
![daily3](images/scrum-master-daily3.png)
![daily3](images/development-daily3.webp)
![daily3](images/scrum-master-daily3.webp)
![daily3](images/development-done-daily3.webp)
![daily3](images/done-task.png)
## Sprint Review 1
Durante el Sprint 1, el equipo registró sus avances en los Daily Standups y en el tablero de GitHub Projects. Se creó el repositorio, se documentaron la visión, las épicas y las historias de usuario, y se desarrolló el programa (`main.py`, `gestion.py`, `persistencia.py` y `validaciones.py`), que registra clientes y motos, crea órdenes de servicio, consulta por placa y guarda la información en JSON.

Al cierre, HU-04 figura como terminada en el tablero, HU-01 y HU-02 continúan en progreso y HU-03 permanece en el Backlog.
![metricas](images/graph-sprint1.png)

**Métricas del Sprint**

* Tareas planificadas: 5 (6 puntos).
* Tareas terminadas: 2 (3 puntos).
* Velocidad: 3 puntos.
* Tasa de terminado: 50 % en puntos (3 de 6) y 40 % en tareas (2 de 5).

**Feedback recibido:** la principal limitación fue el tiempo disponible, ya que el proyecto se desarrolló en 3 días.

### Sprint Retrospective
* **Lo que salió bien:** se creó el repositorio, se documentaron la visión, las épicas y las historias de usuario, y se construyó un programa con las funciones principales de registro y consulta. El trabajo se organizó según los roles y se hizo seguimiento en el tablero.
* **Lo que se puede mejorar:** la administración del tiempo, ya que el proyecto se desarrolló en 3 días y quedaron actividades sin terminar. También se deben probar los criterios de aceptación.
* **Cómo se va a resolver:** se priorizarán las tareas pendientes y se ajustará el compromiso al tiempo disponible.
* **Acciones para el próximo Sprint:**
  1. Distribuir las tareas y sus fechas límite desde el inicio.
  2. Comprometer solo lo que se pueda terminar en el tiempo disponible.
  3. Reservar un espacio para pruebas antes del cierre.
  4. Actualizar el tablero cada vez que cambie el estado de una tarea.
* **Métricas:** velocidad de 3 puntos y tasa de terminado del 50 % (3 de 6 puntos, según el tablero).
* **Conclusión:** el Sprint permitió construir una base del sistema, pero el tiempo disponible no alcanzó para completar todo lo planificado.

## Sprint Review 2
En esta segunda revisión, el equipo verificó el estado del tablero después de continuar con las actividades pendientes. Las 5 tareas planificadas figuran como terminadas: HU-01, HU-02, HU-03, HU-04 y el trabajo del Product Owner.

![sprint2](images/graph-sprint2.png) 

**Métricas al cierre**

* Tareas planificadas: 5 (6 puntos).
* Tareas terminadas: 5 (6 puntos).
* Velocidad: 6 puntos.
* Tasa de terminado: 100 % (6 de 6 puntos).

**Feedback recibido:** La principal limitación, ya que el proyecto se desarrolló en 3 días. Para una próxima ocasión, se propone disponer de más tiempo para el desarrollo del proyecto.

## Sprint Retrospective

* **Lo que salió bien:** se creó el repositorio, se documentaron la visión, las épicas y las historias de usuario, y se construyó un programa con funciones de registro y consulta. El trabajo se organizó según los roles y las 5 tareas figuran como terminadas en el tablero.
* **Lo que se puede mejorar:** la administración del tiempo.
* **Acciones para una próxima ocasión:**
  1. Disponer de más tiempo para el desarrollo del proyecto.
  2. Actualizar el tablero a medida que avance el trabajo.
* **Métricas según el tablero:** velocidad de 6 puntos y tasa de terminado del 100 % (6 de 6 puntos).
* **Conclusión:** el equipo cerró las tareas en el tablero y construyó una base del sistema. El tiempo fue la principal limitación del proyecto.

## Artefactos SCRUM

* **Product Backlog:** las 4 historias de usuario documentadas (HU-01 a HU-04), organizadas dentro de 9 épicas.
* **Sprint Backlog:** las 4 historias comprometidas para el Sprint y la tarea de documentación del Product Owner.
* **Incremento:** software desarrollado por etapas: repositorio inicializado el 14 de diciembre; programa (`main.py`, `gestion.py`, `persistencia.py` y `validaciones.py`) desarrollado por Eduardo Rincon el 15 de diciembre; y documentación de las historias por Karin Hernández. El resultado es un programa de consola para registrar clientes y motos, crear órdenes y consultar por placa.

## Estructura del proyecto
```text
    Proyecto_SCRUM_RinconRasmir_HernandezKarin_SantafeJorge/
    ├── main.py                # Punto de entrada y menú principal
    ├── modulos/
    │   ├── __init__.py        # Define la carpeta como paquete de Python
    │   ├── gestion.py         # Registro de clientes, motos, órdenes y consultas
    │   ├── persistencia.py    # Carga y guardado de datos en JSON
    │   └── validaciones.py    # Validación de cédulas y placas
    ├── datos/
    │   └── taller.json        # Información guardada del taller
    ├── images/                # Capturas del tablero y de los Daily Standups
    ├── .gitignore             # Archivos que Git no debe incluir
    └── README.md              # Documentación del proyecto
```
## Git Graph
![gitgraph](images/git-graph.png)

## Cómo ejecutar

Requiere Python 3. Desde la raíz del proyecto:

```bash
python main.py
```

**Menú interactivo:**

```text
==========================================
   TALLER MOTORÁPIDO - GESTIÓN DE TALLER
==========================================
1. Registrar cliente
2. Registrar motocicleta
3. Crear orden de servicio
4. Consultar estado por placa
5. Salir
==========================================
```

## Descripción de los archivos

### `modulos/persistencia.py`: almacenamiento de datos
Guarda y lee la información en `datos/taller.json`.

| Función | Descripción |
|---|---|
| `cargar_datos()` | Lee el archivo JSON; si no existe, devuelve las listas vacías |
| `guardar_datos(datos)` | Escribe la información en el archivo JSON |

El archivo contiene tres listas: `clientes`, `motos` y `ordenes`. Ejemplo con datos ficticios:

```python
# Cliente
{"cedula": "123456789", "nombre": "Ana Pérez", "celular": "3000000000"}
# Moto
{
    "placa": "ABC12D",
    "cedula_cliente": "123456789",
    "marca": "Yamaha",
    "modelo": "2022",
    "kilometraje": "15000",
}
# Orden
{
    "id_orden": 1,
    "placa": "ABC12D",
    "falla": "Ruido al frenar",
    "mecanico": "Carlos",
    "estado": "Recibida",
}
```

### `modulos/validaciones.py`: validaciones

| Función | Descripción |
|---|---|
| `cedula_existe(datos, cedula)` | Verifica si la cédula ya está registrada |
| `validar_formato_placa(placa)` | Verifica el formato de 3 letras, 2 números y 1 letra |
| `placa_existe(datos, placa)` | Verifica si la placa ya está registrada |

### `modulos/gestion.py`: lógica del taller

| Función | Descripción |
|---|---|
| `registrar_cliente(datos)` | Registra un cliente con cédula, nombre y celular |
| `registrar_moto(datos)` | Registra una moto y la asocia a un cliente |
| `crear_orden(datos)` | Abre una orden y asigna un mecánico (Carlos, Andrés o Mateo) |
| `consultar_por_placa(datos)` | Muestra la moto, su propietario y sus órdenes |

### `main.py`: punto de entrada
Carga los datos, muestra el menú con `mostrar_menu()` y ejecuta en `main()` la opción elegida.