"""Cálculo del reembolso por cancelación para HU-RC-21."""

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from rutacolca.politica import LIMITE_AGENTE, MOTIVOS

MONTO_MAXIMO = Decimal("10000")
CENTAVO = Decimal("0.01")
CIEN = Decimal("100")
HORAS_REEMBOLSO_COMPLETO = Decimal("72")
HORAS_REEMBOLSO_PARCIAL = Decimal("24")


def _decimal_positivo(valor, nombre: str) -> Decimal:
    """Convierte una entrada numérica a Decimal y rechaza valores no finitos."""
    try:
        numero = Decimal(str(valor))
    except (InvalidOperation, TypeError, ValueError) as error:
        raise ValueError(f"{nombre} debe ser un número válido") from error
    if not numero.is_finite():
        raise ValueError(f"{nombre} debe ser un número finito")
    return numero


def _porcentaje_reembolso(horas_antes: Decimal, motivo: str) -> int:
    if motivo in ("clima", "operador"):
        return 100
    if horas_antes >= HORAS_REEMBOLSO_COMPLETO:
        return 100
    if horas_antes >= HORAS_REEMBOLSO_PARCIAL:
        return 50
    return 0


def calcular_reembolso(monto_pagado, horas_antes: float, motivo: str) -> dict:
    """Devuelve el monto, el porcentaje y si se deriva a un supervisor."""
    monto = _decimal_positivo(monto_pagado, "El monto pagado")
    horas = _decimal_positivo(horas_antes, "Las horas antes del tour")

    if monto <= 0 or monto > MONTO_MAXIMO:
        raise ValueError(f"El monto pagado debe ser mayor que cero y no superar {MONTO_MAXIMO}")
    if horas < 0:
        raise ValueError("Las horas antes del tour no pueden ser negativas")
    if not isinstance(motivo, str) or motivo not in MOTIVOS:
        raise ValueError(f"Motivo desconocido {motivo!r}; use uno de {MOTIVOS}")

    porcentaje = _porcentaje_reembolso(horas, motivo)
    monto_reembolso = (monto * porcentaje / CIEN).quantize(CENTAVO, rounding=ROUND_HALF_UP)
    return {
        "monto": monto_reembolso,
        "porcentaje": porcentaje,
        "requiere_supervisor": monto_reembolso > LIMITE_AGENTE,
    }
