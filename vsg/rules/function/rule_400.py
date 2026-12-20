# -*- coding: utf-8 -*-

from vsg import token
from vsg.rules import align_tokens_in_region_between_tokens

lAlign = []
lAlign.append(token.interface_signal_declaration.colon)
lAlign.append(token.interface_constant_declaration.colon)
lAlign.append(token.interface_variable_declaration.colon)
lAlign.append(token.interface_file_declaration.colon)
lAlign.append(token.interface_unknown_declaration.colon)


class rule_400(align_tokens_in_region_between_tokens):
    """
    This rule checks the alignment of the colon for each parameter in the function specification.

    |configuring_keyword_alignment_rules_link|

    **Violation**

    .. code-block:: vhdl

         function average_samples (
           constant a : in integer;
           signal d : out std_logic
         ) return std_logic;

    **Fix**

    .. code-block:: vhdl

         function average_samples (
           constant a : in integer;
           signal d   : out std_logic
         ) return std_logic;
    """

    def __init__(self):
        align_tokens_in_region_between_tokens.__init__(
            self,
            lAlign,
            token.function_specification.open_parenthesis,
            token.function_specification.close_parenthesis,
        )
        self.bIncludeTillBeginningOfLine = True
        self.solution = "Align :."
        self.configuration.remove("case_control_statements_ends_group")
        self.configuration.remove("if_control_statements_ends_group")
        self.configuration.remove("loop_control_statements_ends_group")
