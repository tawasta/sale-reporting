from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    show_sale_report_single_unit_price = fields.Boolean(
        string="Show Single Unit Price",
        help="Print the price of one unit of the product below the Unit Price in the"
        " sale order report, when the line is sold in another unit.",
    )
