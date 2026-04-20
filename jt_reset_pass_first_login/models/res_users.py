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
from odoo import models, fields, api
import secrets


class ResUsers(models.Model):
    _inherit = 'res.users'

    needs_password_reset = fields.Boolean(
        string="Force Password Reset",
        default=True,
    )
    last_password_reset = fields.Datetime(
        string="Last Password Reset",
        default=fields.Datetime.now,
    )
    reset_token = fields.Char(string="Reset Token", copy=False)
    reset_token_expiry = fields.Datetime(string="Reset Token Expiry", copy=False)

    def generate_force_reset_token(self):
        token = secrets.token_urlsafe(32)
        self.sudo().write({
            'reset_token': token,
            'reset_token_expiry': fields.Datetime.add(
                fields.Datetime.now(), hours=24
            ),
        })
        return token

    def clear_force_reset_token(self):
        self.sudo().write({
            'reset_token': False,
            'reset_token_expiry': False,
        })

    @api.model
    def get_user_from_reset_token(self, token):
        if not token:
            return self.browse()
        user = self.sudo().search([
            ('reset_token', '=', token),
            ('reset_token_expiry', '>=', fields.Datetime.now()),
        ], limit=1)
        return user

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'password' in vals:
                vals['last_password_reset'] = fields.Datetime.now()
        return super().create(vals_list)

    def write(self, vals):
        if 'password' in vals:
            vals['last_password_reset'] = fields.Datetime.now()
        return super().write(vals)