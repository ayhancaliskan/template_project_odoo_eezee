from odoo import _, fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    tpl_priority = fields.Selection(
        selection=[
            ("normal", "Normal"),
            ("urgent", "Urgent"),
        ],
        string="Priority",
        default="normal",
    )
    tpl_tag_ids = fields.Many2many(
        comodel_name="tpl.sale.tag",
        string="Tags",
    )

    def action_confirm(self):
        for order in self:
            if not order.partner_id.tpl_customer_code:
                raise UserError(
                    _(
                        "Customer %s has no customer code; "
                        "set it before confirming the order.",
                        order.partner_id.display_name,
                    )
                )
        return super().action_confirm()
