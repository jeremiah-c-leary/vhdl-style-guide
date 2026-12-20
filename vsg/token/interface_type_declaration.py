# -*- coding: utf-8 -*-

from vsg import parser


class type_keyword(parser.keyword):
    """
    unique_id = interface_type_declaration : type_keyword
    """

    def __init__(self, sString):
        super().__init__(sString)


class identifier(parser.identifier):
    """
    unique_id = interface_type_declaration : identifier
    """

    def __init__(self, sString):
        super().__init__(sString)


class is_keyword(parser.keyword):
    """
    unique_id = interface_type_declaration : is_keyword
    """

    def __init__(self, sString):
        super().__init__(sString)
