{
    "name": "POS Contingencia SUNAT",
    "version": "1.0",
    "summary": "Registro de ventas por contingencia SUNAT",
    "author": "Detalles Textiles",
    "category": "Point of Sale",
    "license": "LGPL-3",
    "depends": [
        "point_of_sale",
        "stock",
        "mail",
        "pos_sunat_direct",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/venta_contingencia_wizard_views.xml",
        "views/pos_order_views.xml",
    ],
    "installable": True,
    "application": False,
}
