# -*- coding: utf-8 -*-

from vsg.token import function_specification
from vsg.rules.whitespace_between_token_pairs import Rule

lTokens = []
lTokens.append([function_specification.pure_keyword, function_specification.function_keyword])
lTokens.append([function_specification.impure_keyword, function_specification.function_keyword])


class rule_102(Rule):
    """
    This rule checks for a single space between the **pure**/**impure** keyword and the **function** keyword.

    |configuring_whitespace_rules_link|

    **Violation**

    .. code-block:: vhdl

       pure    function overflow (a: integer) return integer is

    **Fix**

    .. code-block:: vhdl

       pure function overflow (a: integer) return integer is
    """

    def __init__(self):
        super().__init__(lTokens)
