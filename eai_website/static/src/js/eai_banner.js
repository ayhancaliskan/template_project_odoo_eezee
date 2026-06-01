import { registry } from "@web/core/registry";
import { Interaction } from "@web/public/interaction";

// v19 frontend = Interaction framework (publicWidget is removed).
// Toggles an "active" class on a banner card when the visitor clicks it.
export class TplBanner extends Interaction {
    static selector = ".tpl_banner";

    dynamicContent = {
        _root: {
            "t-on-click": () => this.toggle(),
            "t-att-class": () => ({ "tpl_banner--active": this.isActive }),
        },
    };

    setup() {
        this.isActive = false;
    }

    toggle() {
        this.isActive = !this.isActive;
    }
}

registry.category("public.interactions").add("tpl_website.banner", TplBanner);
