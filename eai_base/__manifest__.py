# Copyright 2026 Eezee-IT (<http://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
{
    "name": "Eai Base",
    "version": "19.0.1.0.0",
    "author": "Eezee-It",
    "website": "http://www.eezee-it.com",
    "category": "Base",
    "license": "LGPL-3",
    "summary": "Dependency hub: security groups and root menu for the project.",
    "depends": [
        # Odoo — the whole project's standard surface is declared here, once.
        "base",
        "contacts",
        "sale_management",
        "stock",
        "account",
        "website",
    ],
    "data": [
        "security/eai_security.xml",
        "views/eai_menus.xml",
    ],
    "installable": True,
    "application": False,
}
