"""
Template tags customizadas da loja NovaTech.
"""

from django import template
from decimal import Decimal

register = template.Library()


@register.filter
def moeda(valor):
    """Formata valor como moeda brasileira."""
    try:
        valor = Decimal(str(valor))
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except (ValueError, TypeError):
        return "R$ 0,00"


@register.filter
def parcela(valor, vezes=12):
    """Calcula valor da parcela."""
    try:
        valor = Decimal(str(valor))
        parcela_valor = valor / vezes
        return f"R$ {parcela_valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except (ValueError, TypeError, ZeroDivisionError):
        return "R$ 0,00"
