# -*- coding: utf-8 -*-

from vsg.token import subprogram_body
from vsg.rules.whitespace_before_token import Rule

lTokens = []
lTokens.append(subprogram_body.is_keyword)


class rule_100(Rule):
    """
    This rule checks for a single space before the **is** keyword in a subprogram specification.

    |configuring_whitespace_rules_link|

    **Violation**

    .. code-block:: vhdl

       function overflow (a: integer) return integer     is

    **Fix**

    .. code-block:: vhdl

       function overflow (a: integer) return integer is
    """

    def __init__(self):
        super().__init__(lTokens)
