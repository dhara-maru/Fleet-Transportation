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


class ResCompany(models.Model):
    _inherit = 'res.company'

    enable_force_password_reset = fields.Boolean(
        string="Enable Force Password Reset",
        default=True,
    )
    password_expiry_days = fields.Integer(string="Password Expiry (Days)")


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    module_force_password_reset = fields.Boolean(
        related='company_id.enable_force_password_reset',
        readonly=False,
        string="Force Password Reset",
    )
    password_expiry_days = fields.Integer(
        related='company_id.password_expiry_days',
        readonly=False,
        string="Force Password Reset after (Days)",
    )