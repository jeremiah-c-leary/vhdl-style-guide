# -*- coding: utf-8 -*-

from vsg import deprecated_rule


class rule_002(deprecated_rule.Rule):
    """
    This rule has been superseded by `function_103 <function_rules.html#function-103>`_.
    """

    def __init__(self):
        super().__init__()
        self.message.append("Rule " + self.unique_id + " has been superseded by function_103.")
