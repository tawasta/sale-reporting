from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    show_sale_report_single_unit_price = fields.Boolean(
        string="Show Single Unit Price",
        related="company_id.show_sale_report_single_unit_price",
        readonly=False,
    )
