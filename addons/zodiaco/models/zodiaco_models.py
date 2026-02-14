# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import date

class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Campos de la Guía (Zodiaco/Edad)
    nacimiento = fields.Date(string='Fecha de Nacimiento')
    animal = fields.Char(string='Animal Chino', compute='_compute_animal', store=True)

    # Campos de tu Tarea (Fidelización)
    codigo = fields.Char(string='Código de Socio')
    fidelidad = fields.Char(string='Nivel de Fidelidad', compute='_compute_fidelidad', store=True)

    @api.depends('codigo')
    def _compute_fidelidad(self):
        for record in self:
            if not record.codigo:
                record.fidelidad = "Estándar"
            elif record.codigo.upper().startswith('G'):
                record.fidelidad = "Gold"
            else:
                record.fidelidad = "Premium"

    @api.depends('nacimiento')
    def _compute_animal(self):
        # Lista de animales basada en el ciclo chino (Año 4 = Rata)
        animales_list = [
            'Rata', 'Buey', 'Tigre', 'Conejo',
            'Dragón', 'Serpiente', 'Caballo', 'Cabra',
            'Mono', 'Gallo', 'Perro', 'Cerdo'
        ]
        for record in self:
            if record.nacimiento:
                year = record.nacimiento.year
                indice = (year - 4) % 12
                record.animal = animales_list[indice]
            else:
                record.animal = "Sin fecha"