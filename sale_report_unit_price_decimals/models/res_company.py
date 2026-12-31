from odoo import api, fields, models
from odoo.exceptions import ValidationError

MIN_DECIMALS = 0
MAX_DECIMALS = 6


class ResCompany(models.Model):
    _inherit = "res.company"

    use_sale_report_unit_price_decimal_precision = fields.Boolean(
        string="Custom Unit Price Decimal Precision on Sale report",
        help="Show unit prices on the sale report with the decimal precision below."
        " Disable to fall back to the default Product Price precision",
        default=True,
    )
    sale_report_unit_price_decimal_precision = fields.Integer(
        string="Unit price's Decimal precision on Sale report",
        help="Choose the number of decimals shown on unit prices on the sale report",
        default=2,
    )

    @api.constrains("sale_report_unit_price_decimal_precision")
    def _check_sale_report_unit_price_decimal_precision(self):
        """Keep the printed unit price decimals within a meaningful range."""
        for company in self:
            precision = company.sale_report_unit_price_decimal_precision
            if not MIN_DECIMALS <= precision <= MAX_DECIMALS:
                raise ValidationError(
                    self.env._(
                        "The unit price decimal precision on the sale report "
                        "must be between 0 and 6."
                    )
                )
