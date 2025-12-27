# Odoo 15 Patches

Repositorio con parches para bugs de Odoo 15.

## Modulos

### sale_order_invoice_status_fix

Corrige el error `CacheMiss` que ocurre al crear ordenes de venta.

**Error original:**
```
odoo.exceptions.CacheMiss: 'sale.order(XXXXX,).invoice_status'
```

**Causa:**
El codigo en `addons/sale/models/sale_order.py` linea 561 intenta acceder a `so._origin.invoice_status` para ordenes nuevas que aun no existen en la base de datos.

**Solucion:**
Este modulo hace override del metodo `_compute_field_value` para manejar el caso donde `_origin` no tiene el campo en cache.

## Instalacion

1. Clonar este repositorio en tu carpeta de addons
2. Actualizar lista de aplicaciones en Odoo
3. El modulo se instala automaticamente (`auto_install: True`)

## Compatibilidad

- Odoo 15.0

## Autor

2Market - https://github.com/ehar78
