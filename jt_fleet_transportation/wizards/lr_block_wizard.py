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

class FleetLrBlockWizard(models.TransientModel):
    _name = 'fleet.lr.block.wizard'

    block_reason_id = fields.Many2one('lr.block.reason', string='Block Reason')
    block_note = fields.Text(string='Description')

    def action_block_lr(self):
        self.ensure_one()
        active_id = self.env.context.get('active_id')
        if active_id:
            lr_entry = self.env['fleet.lr.entry'].browse(active_id)
            lr_entry.with_context(mail_notrack=True).write({
                'state': 'blocked',
                'block_reason_id': self.block_reason_id.id,
                'block_note': self.block_note,
            })

            body = Markup(
                f"🚫 <b>Vehicle Blocked!</b><br/>"
                f"<b>Reason:</b> {self.block_reason_id.reason}<br/>"
            )

            if self.block_note:
                body += Markup(
                    f"<b>Note:</b> {self.block_note}"
                )

            lr_entry.message_post(
                body=body,
                message_type='comment',
                subtype_xmlid='mail.mt_note',
            )

        return {'type': 'ir.actions.act_window_close'}



