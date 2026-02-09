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

class FleetLRTripExpLine(models.Model):
    _name = 'fleet.lr.trip.exp.line'
    _description = 'LR Trip Expense'

    lr_id = fields.Many2one('fleet.lr.entry', ondelete='cascade')

    trip_exp_date = fields.Date("Date")
    trip_exp_credit_account = fields.Char("Credit Account")
    trip_exp_debit_account = fields.Char("Debit Account")
    trip_exp_remarks = fields.Char("Remarks")
    trip_exp_amount = fields.Float("Amount")
