# -*- coding: utf-8 -*-

from vsg.token import function_specification
from vsg.rules.whitespace_after_token import Rule

lTokens = []
lTokens.append(function_specification.return_keyword)


class rule_106(Rule):
    """
    This rule checks for a single space after the **return** keyword in a function specification.

    |configuring_whitespace_rules_link|

    **Violation**

    .. code-block:: vhdl

       function overflow (a: integer) return     integer is

    **Fix**

    .. code-block:: vhdl

       function overflow (a: integer) return integer is
    """

    def __init__(self):
        super().__init__(lTokens)
