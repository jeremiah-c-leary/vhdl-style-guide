# -*- coding: utf-8 -*-

from vsg import deprecated_rule


class rule_100(deprecated_rule.Rule):
    """
    This rule was deprecated and replaced with the following rules:

    * :ref:`function_102`
    * :ref:`function_103`
    * :ref:`function_104`
    * :ref:`function_105`
    * :ref:`function_106`
    * :ref:`subprogram_body_100`
    """

    def __init__(self):
        super().__init__()
        self.message.append("Rule " + self.unique_id + " has been replaced with the following rules:")
        self.message.append("  function_102")
        self.message.append("  function_103")
        self.message.append("  function_104")
        self.message.append("  function_105")
        self.message.append("  function_106")
        self.message.append("  subprogram_body_100")
