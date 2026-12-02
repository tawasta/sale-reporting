from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    single_unit_price = fields.Float(
        compute="_compute_single_unit_price",
        help="Price of one single unit of the product (e.g. one can), as defined on the"
        " product itself. Unlike Unit Price, this does not depend on the price list,"
        " the sold quantity or any discounts.",
        min_display_digits="Product Price",
    )

    @api.depends("product_id")
    def _compute_single_unit_price(self):
        """Provide the product's own price per unit for the sale order report."""
        for line in self:
            line.single_unit_price = (
                line.product_id.list_price if line.product_id else 0.0
            )
