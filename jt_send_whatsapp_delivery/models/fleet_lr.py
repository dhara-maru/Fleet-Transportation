from odoo import models
from odoo.tools import format_amount


class FleetLrEntryWhatsapp(models.Model):
    _inherit = 'fleet.lr.entry'

    def send_by_whatsapp(self):
        self.ensure_one()

        partner_name = self.partner_id.name or "Sir/Madam"
        company = self.env.company

        message = f"Dear {partner_name},"
        message += "%0A%0A"

        message += "*LR TRANSPORT DETAILS*"
        message += "%0A────────────────────────%0A"

        # Basic Info
        message += f"LR No: *{self.name or ''}*%0A"

        if self.date:
            message += f"Date: {self.date.strftime('%d/%m/%Y')}%0A"

        state_label = dict(self._fields['state'].selection).get(self.state)
        if state_label:
            message += f"Current Status: *{state_label}*%0A"

        message += "%0A"

        # Party Details
        message += "*PARTY INFORMATION*%0A"

        if self.consignor_id:
            message += f"Consignor: {self.consignor_id.name}%0A"
            if self.consignor_id.city:
                message += f"From: {self.consignor_id.city}%0A"

        if self.consignee_id:
            message += f"Consignee: {self.consignee_id.name}%0A"
            if self.consignee_id.city:
                message += f"To: {self.consignee_id.city}%0A"

        message += "%0A"

        # Vehicle Details
        message += "*DRIVER DETAILS*%0A"

        if self.driver_id:
            message += f"Driver: {self.driver_id.name}%0A"

        message += "%0A"

        # Cargo Details
        message += "*CARGO DETAILS*%0A"

        if self.product_id:
            message += f"Product: {self.product_id.display_name}%0A"

        if self.loading_weight:
            message += f"Loading Weight: {self.loading_weight} {self.wt_type or ''}%0A"

        if self.packages:
            message += f"Packages: {self.packages}%0A"

        message += "%0A"

        # Financial Summary
        message += "*FINANCIAL SUMMARY*%0A"

        currency = company.currency_id

        message += "Total Revenue: " + format_amount(self.env, self.total_revenue, currency) + "%0A"
        message += "Total Cost: " + format_amount(self.env, self.total_cost, currency) + "%0A"
        message += "Net Profit: " + format_amount(self.env, self.total_profit, currency) + "%0A"

        message += "%0A────────────────────────%0A"

        message += "If you have any questions regarding this shipment, please feel free to contact us."
        message += "%0A%0A"

        message += f"Thank you for choosing {company.name}."
        message += "%0A%0A"

        message += "Best Regards,%0A"
        message += f"{self.env.user.name}%0A"
        message += f"{company.name}"

        return {
            'type': 'ir.actions.act_window',
            'name': 'Send LR By Whatsapp',
            'res_model': 'send.whatsapp.msg.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_user_id': self.partner_id.id,
                'default_message': message,
            },
        }