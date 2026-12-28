from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    single_unit_price = fields.Float(
        compute="_compute_single_unit_price",
        help="Unit Price of the line converted to one unit of the product's own unit"
        " of measure, e.g. the price of one can when the line sells a case of cans."
        " Like the Unit Price on the printed order, this includes surcharges"
        " (negative discounts) but not discounts.",
        min_display_digits="Product Price",
    )

    @api.depends("price_unit", "discount", "product_uom_id", "product_id.uom_id")
    def _compute_single_unit_price(self):
        """Provide the line's own price per one unit of the product."""
        for line in self:
            price = line.price_unit
            # The core report prints surcharges inside the Unit Price, so do the
            # same to keep both prices in the cell consistent.
            if line.discount < 0:
                price *= 1 - line.discount / 100.0
            # Section and note lines have no unit, and _compute_price needs one.
            if not line.product_uom_id:
                line.single_unit_price = price
                continue
            line.single_unit_price = line.product_uom_id._compute_price(
                price, line.product_id.uom_id
            )
