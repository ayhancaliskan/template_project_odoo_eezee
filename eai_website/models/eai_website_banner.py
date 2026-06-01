from odoo import fields, models


class TplWebsiteBanner(models.Model):
    _name = "tpl.website.banner"
    _description = "Tpl Website Banner"
    _order = "sequence, id"

    name = fields.Char(required=True, translate=True)
    message = fields.Text(translate=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)
