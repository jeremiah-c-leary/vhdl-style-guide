# -*- coding: utf-8 -*-

import unittest

from vsg.rules import block


class test_rule(unittest.TestCase):
    def test_rule_100(self):
        oRule = block.rule_100()
        self.assertTrue(oRule)
        self.assertEqual(oRule.name, "block")
        self.assertEqual(oRule.identifier, "100")
        self.assertTrue(oRule.deprecated)
