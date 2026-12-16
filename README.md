# Proyecto SCRUM - MotoRápido

# VISIÓN DEL PROYECTO

Desarrollar un sistema de gestión para el taller de motos MotoRápido que permita digitalizar el registro de clientes, motocicletas y órdenes de servicio, facilitando el seguimiento del estado de cada reparación y la asignación de mecánicos.
El sistema busca reemplazar el registro manual en cuadernos, evitar la pérdida de información y mejorar la atención al cliente, permitiendo a Don Hernán y su equipo administrar el taller de manera organizada, sencilla y eficiente.

# OBJETIVOS GENERALES

Diseñar y desarrollar un sistema de gestión de órdenes de servicio para MotoRápido, utilizando Python y almacenamiento en archivos JSON, que permita registrar clientes, motocicletas y órdenes de servicio, consultar el estado de las reparaciones y organizar la información del taller sin depender de conexión a internet.

# DOCUMENTACION 

---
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



## HISTORIA DE USUARIO

---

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

El proyecto se planifica con el marco de trabajo **SCRUM**. En el primer Sprint se desarrolla un incremento funcional que permite registrar clientes y motos, abrir órdenes de servicio y consultar su estado por placa.

Es una aplicación de consola en **Python** que funciona sin conexión a internet, guarda la información en un archivo **JSON**, muestra mensajes claros y valida las placas para evitar errores y registros duplicados.

# Integrantes y roles

| Rol | Integrante | Responsabilidad |
|---|---|---|
| Product Owner | Karin Yarely Hernández Hormiga | Representa a Don Hernán, mantiene y prioriza el Product Backlog, y acepta o rechaza las historias de usuario en la Sprint Review. |
| Scrum Master | Jorge Andres Santafe Guerrero | Facilita las ceremonias de SCRUM, registra los impedimentos y ayuda a resolverlos. |
| Equipo de desarrollo | Rasmir Eduardo Rincon Torrado| Construye en Python el incremento funcional del Sprint 1. |
