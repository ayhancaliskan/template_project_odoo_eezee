# Copyright 2026 Eezee-IT (<http://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
{
    "name": "Eai Sale",
    "version": "19.0.1.0.0",
    "author": "Eezee-It",
    "website": "http://www.eezee-it.com",
    "category": "Sales",
    "license": "LGPL-3",
    "summary": "Sale priority, tags and confirmation guard.",
    "depends": [
        # Custom: _base + siblings only — standard (sale) comes through eai_base.
        "eai_base",
        "eai_partner",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/eai_sale_tag_views.xml",
        "views/sale_order_views.xml",
    ],
    "installable": True,
}
