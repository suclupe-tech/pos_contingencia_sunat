from odoo import fields, models


class PosOrder(models.Model):
    _inherit = "pos.order"

    es_contingencia_sunat = fields.Boolean(
        string="Contingencia SUNAT",
        default=False,
        copy=False,
    )

    fecha_real_contingencia = fields.Date(
        string="Fecha real de venta",
        copy=False,
    )

    motivo_contingencia = fields.Text(
        string="Motivo de contingencia",
        copy=False,
    )
