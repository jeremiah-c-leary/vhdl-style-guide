# -*- coding: utf-8 -*-

from vsg import deprecated_rule


class rule_003(deprecated_rule.Rule):
    """
    This rule has been superseded by `function_104 <function_rules.html#function-104>`_.
    """

    def __init__(self):
        super().__init__()
        self.message.append("Rule " + self.unique_id + " has been superseded by function_104.")
