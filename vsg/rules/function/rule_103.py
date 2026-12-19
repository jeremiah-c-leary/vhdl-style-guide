# -*- coding: utf-8 -*-

from vsg.token import function_specification
from vsg.rules.whitespace_between_token_pairs import Rule

lTokens = []
lTokens.append([function_specification.function_keyword, function_specification.designator])


class rule_103(Rule):
    """
    This rule checks for a single space between **function** keyword and the function designator.

    |configuring_whitespace_rules_link|

    **Violation**

    .. code-block:: vhdl

       function     overflow (a: integer) return integer is

    **Fix**

    .. code-block:: vhdl

       function overflow (a: integer) return integer is
    """

    def __init__(self):
        super().__init__(lTokens)
