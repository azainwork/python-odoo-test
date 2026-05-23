from odoo import _, api, fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        for order in self:
            if order.amount_total < 500000:
                raise UserError(
                    f"Minimal order value adalah 500.000"
                )
        return super().action_confirm()
    
# user klik confirm
# validasi action confirm dari yang udah dibuat
# cek amoun tdulu kalau kurang 500rb itu muncul user erro
# kalau gak kurang dari 500rb itu jalanin fungsi aslinya 
    
