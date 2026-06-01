from odoo import fields, models


class TplSaleTag(models.Model):
    _name = "tpl.sale.tag"
    _description = "Tpl Sale Tag"
    _order = "sequence, name"

    name = fields.Char(required=True, translate=True)
    sequence = fields.Integer(default=10)
    color = fields.Integer(string="Color")
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ("name_uniq", "unique(name)", "A sale tag with this name already exists."),
    ]
