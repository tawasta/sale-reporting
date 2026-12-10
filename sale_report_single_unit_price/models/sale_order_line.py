from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    single_unit_price = fields.Float(
        compute="_compute_single_unit_price",
        help="Price of one single unit of the product (e.g. one can), as defined on the"
        " product itself, converted to the order's currency. Unlike Unit Price, this"
        " does not depend on the price list, the sold quantity or any discounts.",
        min_display_digits="Product Price",
    )

    @api.depends("product_id.list_price", "currency_id", "order_id.date_order")
    def _compute_single_unit_price(self):
        """Provide the product's own price per unit in the order's currency."""
        for line in self:
            product = line.product_id
            line.single_unit_price = product.currency_id._convert(
                product.list_price,
                line.currency_id,
                line.company_id,
                line.order_id.date_order or fields.Date.today(),
            )
