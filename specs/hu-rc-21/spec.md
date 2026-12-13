# HU-RC-21 · Calcular el reembolso por cancelación

## Historia de usuario

Como **agente de soporte** de RutaColca, quiero **calcular el reembolso de una reserva cancelada**, para **proponer el monto correcto y saber si debo derivar el caso a un supervisor**.

## Reglas de negocio

- Una cancelación por **clima** o por **operador** devuelve el 100 % del monto pagado, sin importar la anticipación.
- Si cancela el **cliente** con 72 horas o más antes del tour, corresponde el 100 %.
- Si cancela el **cliente** desde 24 horas inclusive y antes de las 72 horas, corresponde el 50 %.
- Si cancela el **cliente** con menos de 24 horas, corresponde el 0 %.
- El reembolso se expresa en soles como `Decimal`, con dos decimales y redondeo de mitad hacia arriba. Por ejemplo, S/ 60.125 se redondea a S/ 60.13.
- Se requiere supervisor solo cuando el monto del reembolso supera `politica.LIMITE_AGENTE` (S/ 300). Un reembolso igual al límite no se deriva.
- El monto pagado debe ser mayor que S/ 0 y menor o igual a S/ 10 000. Las horas no pueden ser negativas y el motivo debe ser uno de `cliente`, `clima` u `operador`. Si alguna entrada no cumple estas condiciones, se rechaza con `ValueError`.

## Criterios de aceptación

### Escenario 1: el cliente cancela con 72 horas exactas

- **Dado** un pago de S/ 120.00
- **Y** el motivo de cancelación es `cliente`
- **Cuando** se cancela exactamente 72 horas antes del tour
- **Entonces** el porcentaje de reembolso es 100 %
- **Y** el monto devuelto es S/ 120.00
- **Y** no se requiere supervisor

### Escenario 2: el cliente cancela entre 24 y menos de 72 horas

- **Dado** un pago de S/ 120.25
- **Y** el motivo de cancelación es `cliente`
- **Cuando** se cancela 30 horas antes del tour
- **Entonces** el porcentaje de reembolso es 50 %
- **Y** el monto devuelto es S/ 60.13, aplicando redondeo de mitad hacia arriba

### Escenario 3: el cliente cancela con menos de 24 horas

- **Dado** un pago de S/ 120.00
- **Y** el motivo de cancelación es `cliente`
- **Cuando** se cancela 23.9 horas antes del tour
- **Entonces** el porcentaje de reembolso es 0 %
- **Y** el monto devuelto es S/ 0.00
- **Y** no se requiere supervisor

### Escenario 4: el clima o el operador cancela el tour

- **Dado** una reserva con un monto pagado y un motivo de cancelación válido
- **Cuando** el motivo es `clima` o `operador`, independientemente de las horas de anticipación
- **Entonces** el porcentaje de reembolso es 100 %
- **Y** el monto devuelto es igual al monto pagado

| Monto pagado | Motivo | Horas antes | Resultado adicional |
| --- | --- | ---: | --- |
| S/ 520.00 | `clima` | 2 | Se requiere supervisor porque el reembolso supera S/ 300 |
| S/ 120.00 | `operador` | 2 | No se requiere supervisor |

### Escenario 5: la derivación depende de superar el límite del agente

- **Dado** un reembolso calculado conforme a las reglas de cancelación
- **Cuando** su monto supera `politica.LIMITE_AGENTE`
- **Entonces** se requiere derivar el caso a un supervisor
- **Y** si el monto es igual a `politica.LIMITE_AGENTE`, no se deriva

| Monto del reembolso | ¿Requiere supervisor? |
| ---: | --- |
| S/ 300.01 | Sí |
| S/ 300.00 | No |

### Escenario 6: se rechazan entradas inválidas

- **Dado** una solicitud de cálculo de reembolso
- **Cuando** el monto pagado es menor o igual a cero, supera S/ 10 000, las horas son negativas o el motivo no está permitido
- **Entonces** el cálculo rechaza la solicitud con `ValueError`

| Monto pagado | Horas antes | Motivo | Causa del rechazo |
| --- | ---: | --- | --- |
| S/ 0.00 | 10 | `cliente` | El monto debe ser mayor que cero |
| S/ -5.00 | 10 | `cliente` | El monto debe ser mayor que cero |
| S/ 10 000.01 | 10 | `cliente` | El monto supera el máximo permitido |
| S/ 100.00 | -1 | `cliente` | Las horas no pueden ser negativas |
| S/ 100.00 | 10 | `lluvia` | El motivo no está permitido |
