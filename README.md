# Proyecto SCRUM - MotoRápido

# VISIÓN DEL PROYECTO

Desarrollar un sistema de gestión para el taller de motos MotoRápido que permita digitalizar el registro de clientes, motocicletas y órdenes de servicio, facilitando el seguimiento del estado de cada reparación y la asignación de mecánicos.
El sistema busca reemplazar el registro manual en cuadernos, evitar la pérdida de información y mejorar la atención al cliente, permitiendo a Don Hernán y su equipo administrar el taller de manera organizada, sencilla y eficiente.

# OBJETIVOS GENERALES

Diseñar y desarrollar un sistema de gestión de órdenes de servicio para MotoRápido, utilizando Python y almacenamiento en archivos JSON, que permita registrar clientes, motocicletas y órdenes de servicio, consultar el estado de las reparaciones y organizar la información del taller sin depender de conexión a internet.

# DOCUMENTACION 

---

| CÓDIGO | EPICA | DESCRIPCIÓN | Prioridad |
| --- | --- | --- | --- |
| E1 | Gestión de clientes | Registrar clientes | `ALTA` |
| E2 | Gestión de motocicletas | Registrar motos, validar placas y asociarlas a un mecánico. | `ALTA` |
| E3 | Órdenes de servicio | Registrar el ingreso de las motos y asignarlas a un mecánico. | `ALTA` |
| E4 | Seguimiento de reparaciones | Consultar y actualizar el estado de las motos por placas. | `ALTA` |
| E5 | Repuestos y facturación | Registrar repuestos, mano de obra y calcular totales. | `MEDIA` |
| E6 | Historial de motocicletas | Consultar los servicios anteriores de cada moto. | `MEDIA` |
| E7 | Reportes | Consultar ingresos, entregas y facturación diaria. | `BAJA` |
| E8 | Almacenamiento | Almacenar la información registrada en el sistema. | `ALTA` |
| E9 | Control de usuario | Control de permisos por rol | `MEDIA` |

## HISTORIA DE USUARIO

---

#### HU-01 · Registrar cliente y moto

**Como** recepcionista del mostrador (Laura)

**Quiero** registrar los datos del cliente y de su moto en el sistema.

**Para** dejar de depender del cuaderno y que la información no se moje, no se pierda ni sea ilegible

#### **Criterios de aceptación**

1.  ****Dado que registró el cliente, el sistema pide nombre, cédula y celular, y no permite guardar si falta alguno.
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