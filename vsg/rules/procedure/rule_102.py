# -*- coding: utf-8 -*-

from vsg.rules.whitespace_between_token_pairs import Rule
from vsg.token import procedure_specification

lTokens = []
lTokens.append([procedure_specification.procedure_keyword, procedure_specification.designator])


class rule_102(Rule):
    """
    This rule checks for a single space between the **procedure** keyword and the procedure designator.

    |configuring_whitespace_rules_link|

    **Violation**

    .. code-block:: vhdl

       procedure    average_samples is

    **Fix**

    .. code-block:: vhdl

       procedure average_samples is
    """

    def __init__(self):
        super().__init__(lTokens)
