import logging
from odoo import models, api
from odoo.exceptions import CacheMiss

_logger = logging.getLogger(__name__)


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _compute_field_value(self, field):
        """
        Override para corregir el bug de CacheMiss en invoice_status.
        Envuelve la llamada completa en try/except para capturar el error.
        """
        try:
            return super(SaleOrder, self)._compute_field_value(field)
        except CacheMiss as e:
            # Capturar CacheMiss y continuar sin error
            _logger.warning(
                "CacheMiss capturado en _compute_field_value para %s: %s. "
                "Continuando con context mail_activity_automation_skip.",
                field.name, str(e)
            )
            # Reintentar con context para saltar la validacion problematica
            return super(SaleOrder, self.with_context(
                mail_activity_automation_skip=True
            ))._compute_field_value(field)
        except Exception as e:
            # Si es un error de SQL transaction, lo propagamos
            if 'InFailedSqlTransaction' in str(type(e).__name__):
                raise
            _logger.error(
                "Error en _compute_field_value para %s: %s",
                field.name, str(e)
            )
            raise
