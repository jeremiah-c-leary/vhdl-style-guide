# -*- coding: utf-8 -*-

from vsg import deprecated_rule


class rule_100(deprecated_rule.Rule):
    """
    This rule was deprecated and replaced with the following rules:

    * :ref:`procedure_102`
    * :ref:`procedure_103`
    * :ref:`subprogram_body_100`
    """

    def __init__(self):
        super().__init__()
        self.message.append("Rule " + self.unique_id + " has been replaced with the following rules:")
        self.message.append("  procedure_102")
        self.message.append("  procedure_103")
        self.message.append("  subprogram_body_100")
