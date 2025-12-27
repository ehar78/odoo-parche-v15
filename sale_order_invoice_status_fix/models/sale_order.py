import logging
from odoo import models
from odoo.exceptions import CacheMiss

_logger = logging.getLogger(__name__)


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _compute_field_value(self, field):
        """
        Override para corregir el bug de CacheMiss en invoice_status.

        El codigo original en Odoo 15 (sale_order.py:561) hace:
            so._origin.invoice_status != 'upselling'

        Esto falla cuando _origin apunta a un registro que no existe
        en la base de datos (ej: durante creacion de ordenes nuevas).
        """
        if field.name == 'invoice_status' and not self.env.context.get('mail_activity_automation_skip'):
            filtered_self = self._get_orders_for_upselling_check()
        else:
            filtered_self = self.browse()

        # Llamar al metodo padre de Model, saltando el de sale.order
        super(models.Model, self)._compute_field_value(field)

        if field.name != 'invoice_status' or self.env.context.get('mail_activity_automation_skip'):
            return

        upselling_orders = filtered_self.filtered(lambda so: so.invoice_status == 'upselling')
        if not upselling_orders:
            return

        upselling_orders._create_upsell_activity()

    def _get_orders_for_upselling_check(self):
        """
        Obtiene las ordenes que deben ser verificadas para upselling,
        manejando el caso donde _origin.invoice_status no esta disponible.
        """
        result = self.browse()
        for so in self:
            try:
                has_user = so.user_id or so.partner_id.user_id
                if not has_user:
                    continue

                # Verificar si _origin existe y tiene ID valido
                if not so._origin or not so._origin.id:
                    continue

                # Intentar acceder a invoice_status con manejo de error
                try:
                    origin_status = so._origin.invoice_status
                    if origin_status != 'upselling':
                        result |= so
                except CacheMiss:
                    # Si hay CacheMiss, el registro no existe en BD
                    # Lo incluimos para que se procese normalmente
                    _logger.debug(
                        "CacheMiss para invoice_status en sale.order(%s), "
                        "ignorando para verificacion de upselling", so.id
                    )
                    continue
            except Exception as e:
                _logger.warning(
                    "Error verificando orden %s para upselling: %s",
                    so.id, str(e)
                )
                continue
        return result
