from odoo import fields, models
from odoo.tools import SQL
from odoo.tools.sql import column_exists

REPORT_TITLE_FIELDS = (
    "sale_order_quotation_report_title",
    "sale_order_confirmation_report_title",
    "hide_sale_order_report_title",
    "hide_sale_order_report_text",
    "hide_sale_order_report_name",
)


class ResCompany(models.Model):
    _inherit = "res.company"

    sale_order_quotation_report_title = fields.Char(
        string="Quotation Report Title", translate=True
    )
    sale_order_confirmation_report_title = fields.Char(
        string="Order Confirmation Report Title", translate=True
    )
    hide_sale_order_report_title = fields.Boolean()
    hide_sale_order_report_text = fields.Boolean()
    hide_sale_order_report_name = fields.Boolean()

    def _register_hook(self):
        """Create the report title columns when the server restarts.

        Deployments restart the server with the new code before the module
        is updated. Every request reads the company, so a missing column would
        break the whole database until the update. Remove this together with
        the fields, or the columns would be created again.
        """
        super()._register_hook()
        for field_name in REPORT_TITLE_FIELDS:
            if column_exists(self.env.cr, self._table, field_name):
                continue
            # IF NOT EXISTS: several workers may load the registry at once
            self.env.cr.execute(
                SQL(
                    "ALTER TABLE %s ADD COLUMN IF NOT EXISTS %s %s",
                    SQL.identifier(self._table),
                    SQL.identifier(field_name),
                    SQL(self._fields[field_name].column_type[1]),
                )
            )
