from odoo import models, fields
class Registration(models.Model):
    _name = 'class.registration'
    _description = 'Customer Registration'

    name=fields.Char(string='SName',required=True)
    address=fields.Char(string='Saddress',required=True)
    priority = fields.Selection([
        ('C1','C1'),
        ('C2','C2'),
        ('C3','C3')
    ], string='Priority')
    register_date = fields.Date(string="Date of Birth")
    print(name)