from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    single_unit_price = fields.Float(
        compute="_compute_single_unit_price",
        help="Unit Price of the line converted to one unit of the product's own unit"
        " of measure, e.g. the price of one can when the line sells a case of cans."
        " Like Unit Price, this is the price before discounts.",
        min_display_digits="Product Price",
    )

    @api.depends("price_unit", "product_uom_id", "product_id.uom_id")
    def _compute_single_unit_price(self):
        """Provide the line's own price per one unit of the product."""
        for line in self:
            # Section and note lines have no unit, and _compute_price needs one.
            if not line.product_uom_id:
                line.single_unit_price = line.price_unit
                continue
            line.single_unit_price = line.product_uom_id._compute_price(
                line.price_unit, line.product_id.uom_id
            )
