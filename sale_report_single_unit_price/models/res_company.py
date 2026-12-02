from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    show_sale_report_single_unit_price = fields.Boolean(
        string="Show Single Unit Price Column",
        default=True,
        help="Print an extra column with the price of one single unit of the product"
        " in the sale order report.",
    )
    sale_report_single_unit_price_name = fields.Char(
        string="Single Unit Price Column Name",
        translate=True,
        help="Header of the Single Unit Price column in the sale order report. Leave"
        " empty to use the translated default header. Fill in the value of every"
        " language the reports are printed in.",
    )
