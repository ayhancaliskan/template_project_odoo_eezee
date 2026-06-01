# template_project_odoo_eezee

> Template de projet Odoo **odoo.sh** aux conventions **Eezee-IT**, et banc d'essai pour le plugin `agent-coding` sur le harness.
> Layout odoo.sh : les modules vivent **à la racine** du repo (synchronisés vers `~/src/user/`).

## Convention de préfixe

- Préfixe de ce template : **`tpl_`** (placeholder explicite).
- Sur un vrai projet : remplacer `tpl` par le **slug client** (ex. `baobab`, `jmy`, `els`).
- Modules génériques cross-client : préfixe **`xx_`**.
- **Règle de détection** (machine-catchable) : le préfixe du projet = le nom du module `*_profile` moins `_profile`. Il y en a toujours exactement un.

## Modules et dépendances

```
tpl_base      depends: base, contacts, sale_management, stock, account   ← hub technique + sécurité + menu racine
tpl_partner   depends: tpl_base, contacts                                ← hérite res.partner (code client + segment)
tpl_sale      depends: tpl_base, tpl_partner, sale                       ← hérite sale.order + modèle tpl.sale.tag
tpl_website   depends: tpl_base, website                                 ← frontend (banners) + JS + scss
tpl_profile   depends: tpl_base, tpl_partner, tpl_sale, tpl_website      ← agrégateur (Profile/app) = profile_module
```

`tpl_profile` est le **point d'entrée d'installation** : l'installer monte tout le projet.

## Scénarios couverts (pour tester les skills)

| Domaine | Où |
|---|---|
| Héritage de modèle + de vue | `tpl_partner` (res.partner) |
| Override de méthode standard + guard cross-module | `tpl_sale` (`action_confirm` lit `tpl_customer_code`) |
| Nouveau modèle + ACL csv + vues list/form v19 (`<list>`) | `tpl_sale` (`tpl.sale.tag`) |
| M2M, contrainte SQL | `tpl_sale` |
| Sécurité (catégorie, groupes, menu racine) | `tpl_base` |
| **`views/` (backend) vs `templates/` (QWeb frontend)** | `tpl_website` |
| Controller HTTP `website=True` | `tpl_website` (`/tpl/banners`) |
| JS frontend **framework Interaction v19** + scss + bundle assets | `tpl_website/static/src` |
| Méta-module agrégateur (Profile) | `tpl_profile` |

## Cible

Odoo **19.0** Community. Déploiement odoo.sh : `rsync` du repo → `~/src/user/` → `odoo-update && odoosh-restart`.

## Install (vérif locale)

```
-i tpl_profile        # installe tout le projet
```
