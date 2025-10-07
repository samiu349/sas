from odoo import models, fields, api, _
from odoo.exceptions import UserError


class ApprovalRequest(models.Model):
    _inherit = "approval.request"

    request_status = fields.Selection(
        selection_add=[("delivered_department", "Delivered to Department")],
        ondelete={"delivered_department": "set default"},
    )

    def action_deliver_department(self):
        """Final admin action: mark as delivered."""
        self.ensure_one()
        self.request_status = "delivered_department"
        return True

    # ✅ Universal restriction for all other actions
    def _check_delivered_block(self):
        if any(rec.request_status == "delivered_department" for rec in self):
            raise UserError(
                _("You cannot perform this action because this request has already been delivered to the department."))

    # ✅ Block write actions except for status reset (Refuse or Admin)
    def write(self, vals):
        # Allow only admin or refuse actions
        if not self.env.user.has_group("base.group_system"):
            # block any modification if delivered
            if any(rec.request_status == "delivered_department" for rec in self):
                raise UserError(_("You cannot modify a request that has been delivered to the department."))
        return super().write(vals)

    # ✅ Override key workflow methods to block buttons
    def action_approve(self):
        self._check_delivered_block()
        return super().action_approve()

    def action_refuse(self):
        # Refuse is allowed (per your requirement)
        return super().action_refuse()

    def action_cancel(self):
        self._check_delivered_block()
        return super().action_cancel()

    def action_submit(self):
        self._check_delivered_block()
        return super().action_submit()
