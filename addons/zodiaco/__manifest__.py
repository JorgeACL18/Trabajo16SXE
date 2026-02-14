# -*- coding: utf-8 -*-
{
    'name': "Fidelización de Clientes",

    'description': """
Gestión de fidelidad con los clientes
    """,

    'category': 'Sales',
    'author': "Jorge",
    'depends': ['base', 'contacts'],


    'data': [
        'security/ir.model.access.csv',
        'views/zodiaco_views.xml',
    ],

    'installable': True,
    'application': True,
}

