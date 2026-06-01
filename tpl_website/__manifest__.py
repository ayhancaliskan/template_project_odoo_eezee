# Copyright 2026 Eezee-IT (<http://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
{
    "name": "Tpl Website",
    "version": "19.0.1.0.0",
    "author": "Eezee-It",
    "website": "http://www.eezee-it.com",
    "category": "Website",
    "license": "LGPL-3",
    "summary": "Frontend banners: backend-managed records rendered on a public page.",
    "depends": [
        # Tpl
        "tpl_base",
        # Odoo
        "website",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/tpl_website_banner_views.xml",
        "templates/templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "tpl_website/static/src/scss/tpl_banner.scss",
            "tpl_website/static/src/js/tpl_banner.js",
        ],
    },
    "installable": True,
}
