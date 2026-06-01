# Copyright 2026 Eezee-IT (<http://www.eezee-it.com>)
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).
{
    "name": "Eai Partner",
    "version": "19.0.1.0.0",
    "author": "Eezee-It",
    "website": "http://www.eezee-it.com",
    "category": "Contacts",
    "license": "LGPL-3",
    "summary": "Customer code and segment on partners.",
    "depends": [
        # Custom: _base + siblings only — standard (contacts) comes through eai_base.
        "eai_base",
    ],
    "data": [
        "views/res_partner_views.xml",
    ],
    "installable": True,
}
