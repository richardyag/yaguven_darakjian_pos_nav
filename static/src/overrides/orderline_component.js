/** @odoo-module **/
// Gabriel/Armen: the SKU (Internal Reference) in brackets before the product
// name, on the cart AND the printed receipt.
//
// First attempt patched PosOrderline.prototype.getFullProductName() - wrong
// hook. Traced it in the actual deployed bundle: the Orderline COMPONENT's
// own lineScreenValues getter (point_of_sale/app/components/orderline/orderline.js)
// decides the displayed name itself, per mode, and neither path calls
// getFullProductName() at all:
//
//   name: mode === "receipt" ? line.full_product_name : line.orderDisplayProductName.name
//
// Patching lineScreenValues here, after the native getter already picked
// whichever of those two the mode calls for, reaches both without caring
// which one it was - same "patch the one shared spot" reasoning as
// pos_order_line.js's packLotLines, just one level up (the component, not
// the model). default_code is loaded onto product.product explicitly in
// models/pos_session.py (ProductProduct._load_pos_data_fields).
import { patch } from "@web/core/utils/patch";
import { Orderline } from "@point_of_sale/app/components/orderline/orderline";

patch(Orderline.prototype, {
    get lineScreenValues() {
        const vals = super.lineScreenValues;
        const sku = this.line.product_id?.default_code;
        if (sku && vals.name) {
            vals.name = `[${sku}] ${vals.name}`;
        }
        return vals;
    },
});
