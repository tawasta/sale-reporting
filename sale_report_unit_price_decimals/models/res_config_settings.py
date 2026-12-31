from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    use_sale_report_unit_price_decimal_precision = fields.Boolean(
        related="company_id.use_sale_report_unit_price_decimal_precision",
        readonly=False,
    )
    sale_report_unit_price_decimal_precision = fields.Integer(
        related="company_id.sale_report_unit_price_decimal_precision",
        readonly=False,
    )
