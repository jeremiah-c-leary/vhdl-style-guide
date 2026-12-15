# -*- coding: utf-8 -*-

from vsg import parser


class undefined_range(parser.undefined_range):
    """
    unique_id = scalar_incomplete_type_definition : undefined_range
    """

    def __init__(self, sString="<>"):
        super().__init__()
