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

class FleetLRPumpLine(models.Model):
    _name = 'fleet.lr.pump.line'
    _description = 'LR Pump Details'

    lr_id = fields.Many2one('fleet.lr.entry', ondelete='cascade')
    pump_date = fields.Date("Pump Date")
    pump_slip_no = fields.Char("Slip No.")
    pump_name = fields.Char("Pump Name")
    pump_qty = fields.Float("Qty")
    pump_rate = fields.Float("Rate")
    pump_diesel_amt = fields.Float("Diesel Amount")
    pump_cash = fields.Float("Cash")
    pump_total = fields.Float("Total")
