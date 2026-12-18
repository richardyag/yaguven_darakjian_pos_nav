# -*- coding: utf-8 -*-
{
    "name": "Darakjian — POS Navigation (facets + vertical tree)",
    "summary": "Faceted attribute filter bar and on-demand vertical category "
               "tree overlay for the Point of Sale product screen.",
    "description": """
Improves category navigation in the Point of Sale for Darakjian Jewelers:

* A **facet bar** driven by product attributes (metal, stone, type, price…),
  configurable from the settings — without touching any native model.
* A **vertical category tree** in an overlay, opened on demand, showing the full
  hierarchy without giving up the width of the product grid.

Responsive by design: enlarged touch targets on tablet (pointer: coarse) and a dense
view on desktop. All the logic lives inside the module, as inheritance and patches over
the native OWL Point of Sale. No fields of its own added to native models - the one
exception is weight_grams on stock.lot, which is owned and defined by
yaguven_darakjian_etiquetas (hence the added dependency below); this module only reads
it, to print it next to the serial on the cart and the receipt.
""",
    "version": "19.0.1.16.0",
    "category": "Point of Sale",
    "author": "Yagüven C.G.",
    "website": "https://github.com/Darakjian/yaguven_darakjian_pos_nav",
    "license": "LGPL-3",
    # Stock Odoo only, plus the sibling module that owns the piece's weight field.
    "depends": ["point_of_sale", "account", "yaguven_darakjian_etiquetas"],
    "data": [
        "security/ir.model.access.csv",
        "views/darakjian_pos_facet_views.xml",
        "views/account_move_report.xml",
    ],
    # OWL components injected into the POS bundle.
    "assets": {
        "point_of_sale._assets_pos": [
            "yaguven_darakjian_pos_nav/static/src/scss/pos_nav.scss",
            "yaguven_darakjian_pos_nav/static/src/app/store.js",
            "yaguven_darakjian_pos_nav/static/src/app/breadcrumb/breadcrumb.js",
            "yaguven_darakjian_pos_nav/static/src/app/breadcrumb/breadcrumb.xml",
            "yaguven_darakjian_pos_nav/static/src/app/facet_bar/facet_bar.js",
            "yaguven_darakjian_pos_nav/static/src/app/facet_bar/facet_bar.xml",
            "yaguven_darakjian_pos_nav/static/src/app/category_tree/category_tree.js",
            "yaguven_darakjian_pos_nav/static/src/app/category_tree/category_tree.xml",
            "yaguven_darakjian_pos_nav/static/src/app/case_serial_picker/case_serial_picker.js",
            "yaguven_darakjian_pos_nav/static/src/app/case_serial_picker/case_serial_picker.xml",
            "yaguven_darakjian_pos_nav/static/src/overrides/product_screen.js",
            "yaguven_darakjian_pos_nav/static/src/overrides/payment_screen.js",
            "yaguven_darakjian_pos_nav/static/src/overrides/pos_order.js",
            "yaguven_darakjian_pos_nav/static/src/overrides/pos_order_line.js",
            "yaguven_darakjian_pos_nav/static/src/overrides/orderline_component.js",
            "yaguven_darakjian_pos_nav/static/src/overrides/product_screen.xml",
            "yaguven_darakjian_pos_nav/static/src/overrides/product_card.js",
            "yaguven_darakjian_pos_nav/static/src/overrides/product_card.xml",
        ],
    },
    "installable": True,
    "application": False,
    "auto_install": False,
}
