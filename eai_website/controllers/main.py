from odoo import http
from odoo.http import request


class TplWebsiteController(http.Controller):
    @http.route("/tpl/banners", type="http", auth="public", website=True)
    def tpl_banners(self, **kwargs):
        banners = request.env["tpl.website.banner"].sudo().search(
            [("active", "=", True)]
        )
        return request.render(
            "tpl_website.page_banners", {"banners": banners}
        )
