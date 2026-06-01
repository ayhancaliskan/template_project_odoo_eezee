# Copyright 2026 Eezee-IT (<http://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
{
    "name": "Eai Website",
    "version": "19.0.1.0.0",
    "author": "Eezee-It",
    "website": "http://www.eezee-it.com",
    "category": "Website",
    "license": "LGPL-3",
    "summary": "Frontend banners: backend-managed records rendered on a public page.",
    "depends": [
        # Custom: _base + siblings only — standard (website) comes through eai_base.
        "eai_base",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/eai_website_banner_views.xml",
        "templates/templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "eai_website/static/src/scss/eai_banner.scss",
            "eai_website/static/src/js/eai_banner.js",
        ],
    },
    "installable": True,
}
