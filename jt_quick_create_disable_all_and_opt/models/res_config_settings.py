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

from odoo import fields, models, api

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    avoid_quick_create = fields.Boolean(
        string="Avoid Quick Create Globally",
        config_parameter='jt_quick_create_disable_all_and_opt.avoid_quick_create'
    )
    
    avoid_quick_create_model_ids = fields.Many2many(
        'ir.model',
        string="Restricted Models",
        help="Select specific models where quick create should be disabled."
    )

    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        params = self.env['ir.config_parameter'].sudo()
        model_str = params.get_param('jt_quick_create_disable_all_and_opt.avoid_quick_create_model_ids', '')
        if model_str:
            model_ids = [int(id) for id in model_str.split(',') if id.isdigit()]
            res.update(avoid_quick_create_model_ids=[(6, 0, model_ids)])
        return res

    def set_values(self):
        super(ResConfigSettings, self).set_values()
        model_str = ",".join(map(str, self.avoid_quick_create_model_ids.ids))
        self.env['ir.config_parameter'].sudo().set_param('jt_quick_create_disable_all_and_opt.avoid_quick_create_model_ids', model_str)