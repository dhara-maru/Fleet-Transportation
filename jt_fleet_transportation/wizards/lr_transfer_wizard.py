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

from odoo import models, fields
from markupsafe import Markup

class FleetLRTransferWizard(models.TransientModel):
    _name = 'fleet.lr.transfer.wizard'
    _description = 'LR Transfer Wizard'

    lr_id = fields.Many2one('fleet.lr.entry')
    new_vehicle_id = fields.Many2one('fleet.vehicle', string="New Vehicle Number", domain="[('id', '!=', context.get('current_vehicle_id'))]")

    def action_transfer(self):
        self.ensure_one()

        old_lr = self.lr_id
        old_vehicle = old_lr.vehicle_number

        new_lr = old_lr.with_context(
            mail_create_nolog=True,
            mail_notrack=True,
        ).copy({
            'vehicle_number': self.new_vehicle_id.id,
            'state': 'on_the_way',
            'name': 'New',
        })
                
        if old_lr.state == 'blocked':
            old_lr.state = 'transferred'

        old_lr.message_post(
            body=Markup(
                f"Vehicle <b>{old_vehicle.vehicle_number}</b> has been successfully transferred to "
                f"<b>{self.new_vehicle_id.vehicle_number}</b>. <br/>"
                f"New LR <b>{new_lr.name}</b> has been generated for further tracking."
            ),
            message_type='comment',
            subtype_xmlid='mail.mt_note',
        )

        new_lr.message_post(
            body=Markup(
                f"This LR has been created via transfer from <b>{old_vehicle.vehicle_number}</b> "
                f"(LR: <b>{old_lr.name}</b>) to <b>{self.new_vehicle_id.vehicle_number}</b>. <br/>"
                f"Refer original LR <b>{old_lr.name}</b> for previous details."
            ),
            message_type='comment',
            subtype_xmlid='mail.mt_note',
        )

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'fleet.lr.entry',
            'res_id': new_lr.id,
            'view_mode': 'form',
            'target': 'current',
        }

