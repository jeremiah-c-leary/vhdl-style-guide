# -*- coding: utf-8 -*-

from vsg.token import procedure_specification
from vsg.rules.whitespace_between_token_pairs import Rule

lTokens = []
lTokens.append([procedure_specification.designator, procedure_specification.open_parenthesis])


class rule_103(Rule):
    """
    This rule checks for a single space between the procedure designator and the open parenthesis.

    |configuring_whitespace_rules_link|

    **Violation**

    .. code-block:: vhdl

       procedure average_samples    (
           constant a : in integer;
           signal d : out std_logic
         )    is

    **Fix**

    .. code-block:: vhdl

       procedure average_samples (
           constant a : in integer;
           signal d : out std_logic
         ) is
    """

    def __init__(self):
        super().__init__(lTokens)
