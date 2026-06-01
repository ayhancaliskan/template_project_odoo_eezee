from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    tpl_customer_code = fields.Char(
        string="Customer Code",
        copy=False,
        index=True,
        help="Internal reference for this customer.",
    )
    tpl_segment = fields.Selection(
        selection=[
            ("retail", "Retail"),
            ("wholesale", "Wholesale"),
            ("key", "Key Account"),
        ],
        string="Segment",
        default="retail",
    )
