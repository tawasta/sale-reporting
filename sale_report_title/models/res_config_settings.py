from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    sale_order_quotation_report_title = fields.Char(
        related="company_id.sale_order_quotation_report_title",
        readonly=False,
        translate=True,
    )
    sale_order_confirmation_report_title = fields.Char(
        related="company_id.sale_order_confirmation_report_title",
        readonly=False,
        translate=True,
    )
    hide_sale_order_report_title = fields.Boolean(
        related="company_id.hide_sale_order_report_title",
        readonly=False,
    )
    hide_sale_order_report_text = fields.Boolean(
        related="company_id.hide_sale_order_report_text",
        readonly=False,
    )
    hide_sale_order_report_name = fields.Boolean(
        related="company_id.hide_sale_order_report_name",
        readonly=False,
    )
