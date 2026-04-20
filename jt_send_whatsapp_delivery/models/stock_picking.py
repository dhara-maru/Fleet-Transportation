# -*- coding: utf-8 -*-
##############################################################################
#
#    Jupical Technologies Pvt. Ltd.
#    Copyright (C) 2018-TODAY Jupical Technologies(<http://www.jupical.com>).
#    Author: Jupical Technologies Pvt. Ltd.(<http://www.jupical.com>)
#    you can modify it under the terms of the GNU LESSER
#    GENERAL PUBLIC LICENSE (LGPL v3), Version 3.
#
#    It is forbidden to publish, distribute, sublicense, or sell copies
#    of the Software or modified copies of the Software.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU LESSER GENERAL PUBLIC LICENSE (LGPL v3) for more details.
#
#    You should have received a copy of the GNU LESSER GENERAL PUBLIC LICENSE
#    GENERAL PUBLIC LICENSE (LGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################

from odoo import models


class StockPicking(models.Model):

    _inherit = 'stock.picking'

    def send_by_whatsapp(self):
        message = 'Hello '
        message += self.partner_id.name

        message += '%0A%0AWe are glad to inform you that your order (' + self.name + ') has been shipped. '

        message += '%0A%0ADo not hesitate to contact us if you have any question.'
        message += '%0A%0ABest regards,%0A'
        message += self.env.user.name
        message += '%0A'
        message += self.env.user.company_id.name

        return {
            'type': 'ir.actions.act_window',
            'name': 'Delivery By Whatsapp',
            'res_model': 'send.whatsapp.msg.wizard',
            'view_mode': 'form',
            'view_type': 'form',
            'context': {'default_user_id': self.partner_id.id, 'default_message': message},
            'target': 'new',
        }
