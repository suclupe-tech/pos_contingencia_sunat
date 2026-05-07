from odoo import api, fields, models
from odoo.exceptions import UserError


class VentaContingenciaWizard(models.TransientModel):
    _name = "venta.contingencia.wizard"
    _description = "Registrar Venta Contingencia SUNAT"

    pos_config_id = fields.Many2one(
        "pos.config",
        string="Tienda / POS",
        required=True,
    )

    tipo_documento = fields.Selection(
        [
            ("boleta", "Boleta"),
            ("factura", "Factura"),
        ],
        string="Tipo de documento",
        required=True,
    )

    partner_id = fields.Many2one(
        "res.partner",
        string="Cliente",
        required=True,
    )

    fecha_real = fields.Date(
        string="Fecha real de venta",
        required=True,
    )

    motivo_contingencia = fields.Text(
        string="Motivo de contingencia",
        required=True,
    )

    metodo_pago_id = fields.Many2one(
        "pos.payment.method",
        string="Método de pago",
        required=True,
    )

    line_ids = fields.One2many(
        "venta.contingencia.wizard.line",
        "wizard_id",
        string="Productos",
    )

    @api.constrains("fecha_real")
    def _check_fecha_real(self):
        for rec in self:
            if rec.fecha_real > fields.Date.today():
                raise UserError("No puedes registrar ventas futuras.")


class VentaContingenciaWizardLine(models.TransientModel):
    _name = "venta.contingencia.wizard.line"
    _description = "Linea Venta Contingencia"

    wizard_id = fields.Many2one("venta.contingencia.wizard")

    product_id = fields.Many2one(
        "product.product",
        string="Producto",
        required=True,
    )

    qty = fields.Float(
        string="Cantidad",
        required=True,
        default=1,
    )

    price_unit = fields.Float(
        string="Precio Unitario",
        required=True,
    )
