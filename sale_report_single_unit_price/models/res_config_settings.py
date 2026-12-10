from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    show_sale_report_single_unit_price = fields.Boolean(
        string="Show Single Unit Price Column",
        related="company_id.show_sale_report_single_unit_price",
        readonly=False,
    )
    sale_report_single_unit_price_name = fields.Char(
        string="Single Unit Price Column Name",
        related="company_id.sale_report_single_unit_price_name",
        readonly=False,
    )
